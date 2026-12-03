"""Rebuild a clean TrenchLab database from a good (older) backup plus whatever is still readable
in a damaged newer copy.

Used once, 2026-12-01, after scans killed by the 9-minute timeout saved a half-written database
(the damage was confined to the `samples` table and the pools/samples indexes).

  python research/repair_db.py GOOD_BACKUP.sqlite DAMAGED.sqlite OUT.sqlite

- every table except `samples` is copied from the damaged copy (those b-trees were intact),
  rows replaced by primary key, so duplicates collapse;
- `samples` = everything in the good backup + rows in the damaged copy newer than the backup;
- rows that the corrupt pages scrambled (wrong column types) are deleted;
- the result must pass pragma integrity_check or the script exits 1.
"""
import sqlite3
import sys

NUMERIC = ("real", "integer", "null")


def main(good_path, damaged_path, out_path):
    good = sqlite3.connect(f"file:{good_path}?mode=ro", uri=True)
    live = sqlite3.connect(f"file:{damaged_path}?mode=ro", uri=True)
    out = sqlite3.connect(out_path)
    out.execute("pragma journal_mode=delete")

    schema = {r[0]: (r[1], r[2]) for r in live.execute(
        "select name,type,sql from sqlite_master where sql is not null and type in ('table','index')")}
    tables = [n for n, (t, _) in schema.items() if t == "table" and n != "sqlite_sequence"]
    for n in tables:
        out.execute(schema[n][1])
    for n, (t, sql) in schema.items():
        if t == "index" and not n.startswith("sqlite_autoindex"):
            out.execute(sql)
    out.commit()

    counts = {}
    for tb in tables:
        if tb == "samples":
            continue
        cols = [r[1] for r in live.execute(f"pragma table_info({tb})")]
        q, ph = ",".join(cols), ",".join("?" * len(cols))
        cur = live.execute(f"select {q} from {tb}")
        n = 0
        for chunk in iter(lambda: cur.fetchmany(20000), []):
            out.executemany(f"insert or replace into {tb}({q}) values({ph})", chunk)
            n += len(chunk)
        counts[tb] = n
    out.commit()

    cutoff = good.execute("select max(ts) from samples").fetchone()[0]
    cur = good.execute("select pool_address,ts,price_usd,liquidity_usd from samples")
    n = 0
    for chunk in iter(lambda: cur.fetchmany(50000), []):
        out.executemany("insert or ignore into samples values(?,?,?,?)", chunk)
        n += len(chunk)
    counts["samples (from backup)"] = n
    cur = live.execute("select pool_address,ts,price_usd,liquidity_usd from samples where ts>?", (cutoff,))
    n = 0
    for chunk in iter(lambda: cur.fetchmany(50000), []):
        out.executemany("insert or ignore into samples values(?,?,?,?)", chunk)
        n += len(chunk)
    counts["samples (salvaged, newer)"] = n
    out.commit()

    try:
        for name, seq in live.execute("select name,seq from sqlite_sequence"):
            out.execute("insert or replace into sqlite_sequence(name,seq) values(?,?)", (name, seq))
        out.commit()
    except sqlite3.DatabaseError:
        pass

    # rows scrambled by the damaged pages
    d = out.execute(
        "delete from samples where typeof(pool_address)!='text' or typeof(ts)!='real' "
        "or typeof(price_usd) not in ('real','integer','null') "
        "or typeof(liquidity_usd) not in ('real','integer','null')").rowcount
    p = out.execute("delete from pools where first_seen_ts is null or typeof(first_seen_ts)!='real'").rowcount
    counts["garbage samples removed"] = d
    counts["garbage pools removed"] = p
    for tb, col in [("observations", "ts"), ("paper_positions", "entry_ts"), ("paper_equity", "ts"),
                    ("paper_skips", "ts"), ("copy_events", "ts"), ("clusters", "ts"), ("alerts", "ts")]:
        try:
            r = out.execute(f"delete from {tb} where typeof({col}) not in ('real','integer')").rowcount
            if r:
                counts[f"garbage {tb} removed"] = r
        except sqlite3.OperationalError:
            pass
    out.commit()

    ok = out.execute("pragma integrity_check").fetchall()
    for k, v in counts.items():
        print(f"{k:32} {v}")
    print("integrity_check:", ok)
    out.execute("vacuum")
    out.close()
    return 0 if ok == [("ok",)] else 1


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
