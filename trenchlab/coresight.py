"""Read-only CoreSight API client, probe, call archiver, and Books D/E driver."""
from datetime import datetime
import json
import os
import statistics
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://coresightbot.app/api/v1"
USER_AGENT = "trenchlab/0.1 (read-only research scanner)"
PROBE_ENDPOINTS = [
    ("calls", "/calls?limit=5"),
    ("rejects", "/rejects?limit=5"),
    ("smart_wallets", "/smart-wallets?limit=10"),
    ("stats", "/stats"),
]


def _redact(obj, secret):
    """Recursively replace any occurrence of `secret` in strings with '[REDACTED]'."""
    if not secret:
        return obj
    if isinstance(obj, str):
        return obj.replace(secret, "[REDACTED]")
    if isinstance(obj, list):
        return [_redact(v, secret) for v in obj]
    if isinstance(obj, dict):
        return {(_redact(k, secret) if isinstance(k, str) else k): _redact(v, secret) for k, v in obj.items()}
    return obj


def _parse_body(raw_bytes, api_key):
    text = raw_bytes.decode("utf-8", errors="replace")
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        parsed = text[:4000]
    return _redact(parsed, api_key)


def fetch_endpoint(path, api_key, timeout=20):
    """GET a CoreSight API path and return (status_code, redacted_body)."""
    url = BASE + path
    req = urllib.request.Request(
        url,
        headers={
            "x-api-key": api_key,
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, _parse_body(resp.read(), api_key)
    except urllib.error.HTTPError as e:
        raw = e.read() if e.fp else b""
        return e.code, _parse_body(raw, api_key)
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        return 0, {"error": _redact(str(e), api_key)}


def _summary_line(name, code, body):
    if code == 200 and isinstance(body, dict):
        data = body.get("data")
        meta = body.get("meta") if isinstance(body.get("meta"), dict) else {}
        count = len(data) if isinstance(data, list) else "-"
        delay = meta.get("delay_minutes", "-")
        if isinstance(data, list) and data and isinstance(data[0], dict):
            keys = ",".join(list(data[0].keys())[:8])
        else:
            keys = ",".join(list(body.keys())[:8])
        return f"[coresight] {name:<14} HTTP {code} | count={count} | delay={delay}m | keys={keys}"
    err = body.get("error", body) if isinstance(body, dict) else body
    if isinstance(err, dict):
        msg = f"{err.get('code', '?')}: {err.get('message', '')}".strip(": ")
    else:
        msg = str(err)[:120]
    return f"[coresight] {name:<14} HTTP {code} | {msg}"


def probe(api_key, out_dir="probe", fetch=fetch_endpoint, log=print):
    """Fetch a small sample from CoreSight endpoints and save redacted JSON snapshots."""
    if not api_key:
        raise ValueError("CORESIGHT_API_KEY is empty")
    os.makedirs(out_dir, exist_ok=True)
    results = {}
    for name, path in PROBE_ENDPOINTS:
        code, body = fetch(path, api_key)
        body = _redact(body, api_key)
        payload = {"endpoint": path, "status": code, "body": body}
        out_path = os.path.join(out_dir, f"coresight_{name}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        log(_redact(_summary_line(name, code, body), api_key))
        results[name] = payload
    return results


def _parse_iso(s):
    if not s or not isinstance(s, str):
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def fetch_calls_page(api_key, limit=50, cursor=None, fetch=fetch_endpoint):
    """Fetch one page of CoreSight /calls and return (data_list, meta_dict)."""
    path = f"/calls?limit={int(limit)}"
    if cursor:
        path += f"&cursor={urllib.parse.quote(cursor, safe='')}"
    code, body = fetch(path, api_key)
    if code != 200 or not isinstance(body, dict):
        raise RuntimeError(f"CoreSight /calls HTTP {code}")
    return body.get("data") or [], body.get("meta") or {}


class _Stub:
    def __init__(self, mint, symbol=None):
        self.address = mint
        self.token_mint = mint
        self.symbol = symbol or mint[:6]


def _book_e_reject_reason(item, pool, cc, now, auditor, cabal):
    if (pool.liquidity_usd or 0) < cc.get("filtered_min_liquidity_usd", 10000):
        return "cs_e:liquidity_too_low"
    if (item.get("bundler_rate") or 0) > cc.get("max_bundler_rate", 20):
        return "cs_e:bundler_high"
    if (item.get("rug_ratio") or 0) > cc.get("max_rug_ratio", 10):
        return "cs_e:rug_ratio_high"
    if (item.get("top10_rate") or 0) > cc.get("max_top10_rate", 30):
        return "cs_e:top10_high"
    mint = item["mint"]
    if auditor is not None:
        ok, akills, _ = auditor.audit(mint)
        if not ok:
            return "cs_e:" + akills[0].split("(")[0]
    if cabal is not None and cabal.enabled:
        known = auditor.known_accounts.get(mint) if auditor else None
        res = cabal.check(mint, now, known)
        if res is not None and res[0]:
            return "cs_e:" + res[0][0].split("(")[0]
    return None


def _book_g_reject_reason(item, pool, cg):
    tiers = set(cg.get("allowed_tiers", [1, 5]))
    tier = item.get("tier")
    if tiers and tier not in tiers:
        return f"cs_g:tier_{tier}_excluded"
    if (pool.liquidity_usd or 0) < cg.get("min_liquidity_usd", 15000):
        return "cs_g:liquidity_too_low"
    if (item.get("bundler_rate") or 0) > cg.get("max_bundler_rate", 15):
        return "cs_g:bundler_high"
    if (item.get("rug_ratio") or 0) > cg.get("max_rug_ratio", 5):
        return "cs_g:rug_ratio_high"
    if (item.get("top10_rate") or 0) > cg.get("max_top10_rate", 30):
        return "cs_g:top10_high"
    return None


def sync_and_trade(db, cfg, now, trader_d=None, trader_e=None, auditor=None, cabal=None,
                   pricer=None, api_key=None, fetch=fetch_endpoint, log=print, trader_g=None):
    """Archive CoreSight calls and paper-trade fresh live calls on Books D and E."""
    key = (api_key if api_key is not None else os.environ.get("CORESIGHT_API_KEY", "")).strip()
    if not key:
        return 0, 0, 0

    cc = cfg.get("coresight", {})
    is_backfill = db.coresight_count() == 0
    max_pages = cc.get("backfill_max_pages", 25) if is_backfill else 1
    limit = cc.get("page_limit", 50)
    max_age_s = cc.get("max_signal_age_min", 35) * 60

    cursor = None
    new_archived = 0
    live_calls = []
    for _ in range(max_pages):
        data, meta = fetch_calls_page(key, limit=limit, cursor=cursor, fetch=fetch)
        delay_min = meta.get("delay_minutes")
        for item in data:
            mint = item.get("mint")
            if not mint:
                continue
            is_new = not db.has_coresight_call(mint)
            called_at = _parse_iso(item.get("called_at"))
            visible_at = _parse_iso(item.get("visible_at"))
            out = item.get("outcome") or {}
            peak_at = _parse_iso(out.get("peak_at"))
            row = (
                mint,
                item.get("symbol"),
                item.get("name"),
                called_at,
                visible_at,
                item.get("tier"),
                item.get("market_cap_at_call"),
                item.get("liquidity_at_call"),
                item.get("holders_at_call"),
                item.get("alpha_score"),
                item.get("rug_ratio"),
                item.get("bundler_rate"),
                item.get("top10_rate"),
                item.get("smart_money_count"),
                out.get("status"),
                out.get("peak_multiple"),
                out.get("peak_market_cap"),
                peak_at,
                now,
                json.dumps(item, separators=(",", ":")),
            )
            db.upsert_coresight_call(row)
            if is_new:
                new_archived += 1
                if visible_at is not None and -60 <= (now - visible_at) <= max_age_s:
                    live_calls.append((item, visible_at, delay_min))
        if not meta.get("has_more") or not meta.get("cursor"):
            break
        cursor = meta["cursor"]
    db.commit()

    entries_d = entries_e = 0
    if live_calls and (trader_d is not None or trader_e is not None or trader_g is not None):
        if pricer is None:
            from .copytrade import CandlePricer
            pricer = CandlePricer(cfg["network"])
        for item, visible_at, delay_min in reversed(live_calls):
            mint = item["mint"]
            try:
                pool = pricer.top_pool(mint)
            except Exception as e:
                log(f"[CS] pool lookup failed for {mint[:6]}: {e}")
                continue
            if pool is None:
                stub = _Stub(mint, item.get("symbol"))
                if trader_d is not None:
                    db.paper_skip(now, stub, "cs:no_pool", "D")
                if trader_e is not None:
                    db.paper_skip(now, stub, "cs:no_pool", "E")
                if trader_g is not None:
                    db.paper_skip(now, stub, "cs_g:no_pool", "G")
                continue

            db.upsert_first_seen(pool, now, ["coresight_call"], now + 24 * 3600)
            db.extend_tracking(pool.address, now + 24 * 3600)
            db.add_sample(pool.address, now, pool.price_usd, pool.liquidity_usd)

            info = {
                "cs_tier": item.get("tier"),
                "cs_alpha": item.get("alpha_score"),
                "cs_bundler": item.get("bundler_rate"),
                "cs_smart": item.get("smart_money_count"),
                "cs_delay_m": delay_min,
                "cs_lag_s": int(now - visible_at),
            }
            if trader_d is not None:
                if (pool.liquidity_usd or 0) < cc.get("min_liquidity_usd", 5000):
                    db.paper_skip(now, pool, "cs:liquidity_too_low", "D")
                elif trader_d.on_signal(pool, item.get("alpha_score"), now, extra=info):
                    entries_d += 1
            if trader_e is not None:
                rej = _book_e_reject_reason(item, pool, cc, now, auditor, cabal)
                if rej:
                    db.paper_skip(now, pool, rej, "E")
                elif trader_e.on_signal(pool, item.get("alpha_score"), now, extra=info):
                    entries_e += 1
            if trader_g is not None:
                cg = cfg.get("coresight_g", {})
                rej_g = _book_g_reject_reason(item, pool, cg)
                if rej_g:
                    db.paper_skip(now, pool, rej_g, "G")
                else:
                    trader_g.on_signal(pool, item.get("alpha_score"), now, extra=info)
        db.commit()

    return new_archived, entries_d, entries_e


def coresight_report(db):
    """Breakdown of archived CoreSight calls by tier, bundler rate, and smart money."""
    rows = db.all_coresight_calls()
    if not rows:
        return ""
    measured = [r for r in rows if r["peak_multiple"] is not None]
    lines = [
        "",
        f"CORESIGHT ARCHIVE ({len(rows)} calls archived, {len(measured)} measured)",
        f"{'group':<22}{'n':>6}{'meas':>6}{'med peak':>10}{'>=2x%':>7}{'>=5x%':>7}",
    ]

    def add_row(label, subset):
        m = [r["peak_multiple"] for r in subset if r["peak_multiple"] is not None]
        med_p = f"{statistics.median(m):.2f}x" if m else "-"
        p2 = f"{sum(1 for x in m if x >= 2.0) / len(m) * 100:.0f}%" if m else "-"
        p5 = f"{sum(1 for x in m if x >= 5.0) / len(m) * 100:.0f}%" if m else "-"
        lines.append(f"{label:<22}{len(subset):>6}{len(m):>6}{med_p:>10}{p2:>7}{p5:>7}")

    add_row("all archived", rows)
    for t in sorted({r["tier"] for r in rows if r["tier"] is not None}):
        add_row(f"tier {t}", [r for r in rows if r["tier"] == t])
    add_row("bundler 0%", [r for r in rows if (r["bundler_rate"] or 0) == 0])
    add_row("bundler >0-20%", [r for r in rows if 0 < (r["bundler_rate"] or 0) <= 20])
    add_row("bundler >20%", [r for r in rows if (r["bundler_rate"] or 0) > 20])
    add_row("smart money 0", [r for r in rows if (r["smart_money_count"] or 0) == 0])
    add_row("smart money 1-4", [r for r in rows if 1 <= (r["smart_money_count"] or 0) <= 4])
    add_row("smart money 5+", [r for r in rows if (r["smart_money_count"] or 0) >= 5])
    return "\n".join(lines)
