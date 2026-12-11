"""Read-only CoreSight API client and one-off probe."""
import json
import os
import urllib.error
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
