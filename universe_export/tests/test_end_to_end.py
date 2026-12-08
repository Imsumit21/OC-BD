"""End-to-end test of tools/grab.py against a throwaway local Postgres.

It loads a sample of an already downloaded slice into a temporary database, plays the part of the
Explorer's CSV button for every query the tool asks for, and checks that the result is row-for-row
identical to the sample and that every refusal case is refused.

    python3 -I tests/test_end_to_end.py

Needs: PostgreSQL binaries (initdb, pg_ctl, psql) and one finished slice to sample from.
  GRAB_TEST_PGBIN   folder with the binaries   (default /opt/homebrew/opt/postgresql@15/bin)
  GRAB_TEST_SLICE   finished slice folder      (default ../py9-s1)
  GRAB_TEST_DIR     where to work              (default a new folder under /tmp; removed afterwards)
Nothing outside the work folder is changed, and no data leaves this computer.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
BIN = Path(os.environ.get("GRAB_TEST_PGBIN", "/opt/homebrew/opt/postgresql@15/bin"))
REAL = Path(os.environ.get("GRAB_TEST_SLICE", HERE / "py9-s1"))
S = Path(os.environ["GRAB_TEST_DIR"]) if os.environ.get("GRAB_TEST_DIR") else Path(tempfile.mkdtemp(prefix="grabtest-", dir="/tmp"))
PGDATA, SOCK, PORT = S / "pgdata", S / "sock", "54329"
UE = S / "ue" / "universe_export"
DL = S / "ue" / "dl"
ENV = {**os.environ, "GRAB_DOWNLOADS": str(DL), "GRAB_NO_CLIPBOARD": "1"}
PSQL = [str(BIN / "psql"), "-h", str(SOCK), "-p", PORT, "-U", "agentenv", "-v", "ON_ERROR_STOP=1", "-q"]


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def psql(db, sql=None, file=None, extra=()):
    cmd = PSQL + ["-d", db, *extra] + (["-c", sql] if sql else ["-f", str(file)])
    r = sh(cmd)
    if r.returncode:
        raise RuntimeError(f"psql failed: {r.stderr[:1500]}")
    return r.stdout


def setup_cluster():
    if PGDATA.exists():
        sh([str(BIN / "pg_ctl"), "-D", str(PGDATA), "stop", "-m", "immediate"])
        shutil.rmtree(PGDATA)
    SOCK.mkdir(exist_ok=True)
    r = sh([str(BIN / "initdb"), "-D", str(PGDATA), "-U", "agentenv", "--auth=trust", "-E", "UTF8"])
    assert r.returncode == 0, r.stderr
    r = sh([str(BIN / "pg_ctl"), "-D", str(PGDATA), "-l", str(S / "pg.log"), "-w", "start", "-o",
            f"-p {PORT} -k {SOCK} -c listen_addresses='' -c timezone=UTC"])
    assert r.returncode == 0, r.stdout + r.stderr
    psql("postgres", "CREATE DATABASE agentenv")


def build_db():
    schema = json.loads((REAL / "_schema" / "schema.json").read_text())
    ddl, loads, expected = [], [], {}
    for s in sorted({t["schema"] for t in schema}):
        if s != "public":
            ddl.append(f'CREATE SCHEMA "{s}";')
    for t in schema:
        cols = []
        for c in t["columns"]:
            d = f'"{c["name"]}" {c["type"]}'
            if c["generated"]:
                d += f' GENERATED ALWAYS AS ({c["generated"]}) STORED'
            else:
                d += " NOT NULL" if c["not_null"] else ""
                if c["default"] and "nextval" not in c["default"]:
                    d += f' DEFAULT {c["default"]}'
            cols.append(d)
        cons = [k for k in t["keys"] if k.startswith(("PRIMARY KEY", "UNIQUE"))]
        ddl.append(f'CREATE TABLE "{t["schema"]}"."{t["table"]}" ({", ".join(cols + cons)});')
    # a table with no primary key and duplicate rows, to exercise the fallback ordering
    ddl.append('CREATE TABLE "contacts"."nopk_test" (a text, b integer);')
    ddl.append("INSERT INTO contacts.nopk_test SELECT 'dup', 1 FROM generate_series(1, 3);")
    ddl.append("INSERT INTO contacts.nopk_test SELECT 'row ' || g, g FROM generate_series(1, 400) g;")
    (S / "ddl.sql").write_text("\n".join(ddl))
    psql("agentenv", file=S / "ddl.sql")
    for t in schema:
        if t["table"] in ("_clock_binding", "_files"):
            continue
        path = REAL / "raw" / t["schema"] / f'{t["table"]}.jsonl'
        lines = [l for l in path.read_text(encoding="utf-8").split("\n") if l]
        if len(lines) > 500:
            step = len(lines) // 480
            picked = lines[::step][:480]
            if t["table"] == "gmail_messages":   # keep the newest and the largest message
                newest = max(lines, key=lambda l: json.loads(l)["date"])
                biggest = max(lines, key=len)
                picked = list(dict.fromkeys(picked + [newest, biggest]))
            lines = picked
        name = f'{t["schema"]}.{t["table"]}'
        expected[name] = lines
        if not lines:
            continue
        cols = ", ".join(f'"{c["name"]}"' for c in t["columns"] if not c["generated"])
        payload = "[" + ",".join(lines) + "]"
        assert "$grabtest$" not in payload
        loads.append(f'INSERT INTO "{t["schema"]}"."{t["table"]}" ({cols}) SELECT {cols} FROM '
                     f'json_populate_recordset(null::"{t["schema"]}"."{t["table"]}", $grabtest${payload}$grabtest$);')
    (S / "load.sql").write_text("\n".join(loads), encoding="utf-8")
    psql("agentenv", file=S / "load.sql")
    psql("agentenv", "ANALYZE")
    return expected


def grab(*args, ok=True):
    r = sh([sys.executable, "-I", str(UE / "tools" / "grab.py"), *args], env=ENV)
    if ok and r.returncode:
        raise RuntimeError(f"grab {args} failed:\n{r.stdout}\n{r.stderr}")
    return r.stdout + r.stderr


COUNTER = [0]


def export(tag):
    """Run the pending query of a slice folder the way the CSV button would; return (id, file)."""
    plan = json.loads((UE / tag / "queries" / "plan.json").read_text())
    done = {p.stem for p in (UE / tag / "chunks").glob("*.jsonl")}
    todo = [p for p in plan if p["id"] not in done]
    if not todo:
        return None, None
    sql = UE / tag / "queries" / f"{todo[0]['id']}.sql"
    assert len(sql.read_text()) <= 3800
    COUNTER[0] += 1
    out = DL / f"pgweb-{1800000000 + COUNTER[0]}.csv"
    DL.mkdir(parents=True, exist_ok=True)
    psql("agentenv", file=sql, extra=["--csv", "-o", str(out)])
    return todo[0]["id"], out


def run_to_end(tag, limit=400):
    for _ in range(limit):
        cid, _ = export(tag)
        if cid is None:
            return
        grab("save")
    raise RuntimeError("did not finish")


def main():
    setup_cluster()
    expected = build_db()
    expected["contacts.nopk_test"] = None
    if UE.parent.exists():
        shutil.rmtree(UE.parent)
    (UE / "tools").mkdir(parents=True)
    shutil.copy(HERE / "tools" / "grab.py", UE / "tools" / "grab.py")
    results = []

    # 1. wrong slice: an S1 database offered as S2 must be refused at the schema step
    grab("start", "s2", "--into", "trial-s2")
    export("trial-s2")
    out = grab("save", ok=False)
    results.append(("wrong slice refused", "not an S2 database" in out and not (UE / "trial-s2" / "_schema").exists(), out.strip()[:200]))

    # 2. edited database: a _changelog row must be refused
    psql("agentenv", "INSERT INTO public._changelog (id, schema_name, table_name, operation, summary) VALUES (1,'gmail','gmail_messages','INSERT','x')")
    grab("start", "s1", "--into", "trial-edited")
    export("trial-edited")
    out = grab("save", ok=False)
    results.append(("edited database refused", "recorded edits" in out, out.strip()[:160]))
    psql("agentenv", "DELETE FROM public._changelog")

    # 3. full S1 run with small downloads so slicing is exercised on many tables
    out = grab("start", "s1")
    results.append(("start prints checklist", "Base universe 'py9-s1'" in out and "a-schema" in out, ""))
    export("py9-s1"); grab("save")                      # schema
    info = json.loads((UE / "py9-s1" / "slice.json").read_text())
    n_size = sum(p["kind"] == "size" for p in json.loads((UE / "py9-s1" / "queries" / "plan.json").read_text()))
    for _ in range(n_size):
        export("py9-s1"); out = grab("save")
    results.append(("sizing -> auto plan", "Planned" in out, re.search(r"Sizing done.*", out).group(0) if "Sizing done" in out else out[-200:]))
    out = grab("plan", "--target-mb", "0.5", "--max-rows", "150")
    results.append(("re-plan small", "Planned" in out, re.search(r"Planned \d+ downloads", out).group(0)))

    # 3a. a truncated download must be refused and not block the retry
    cid, f = export("py9-s1")
    data = f.read_text(encoding="utf-8")
    f.write_text(data[: len(data) // 2], encoding="utf-8")
    out = grab("save", ok=False)
    results.append(("truncated download refused", "NOT saved" in out and cid not in {p.stem for p in (UE / "py9-s1" / "chunks").glob("*.jsonl")}, out.strip()[:140]))

    # 3b. database changed mid-way must be refused
    psql("agentenv", "INSERT INTO gmail.gmail_threads (id, user_email) VALUES ('zz-extra', 'x@y.z')")
    export("py9-s1")
    out = grab("save", ok=False)
    results.append(("changed database refused", "different database" in out, out.strip()[:140]))
    psql("agentenv", "DELETE FROM gmail.gmail_threads WHERE id = 'zz-extra'")

    # 3c. a file from the older tool (no slice tag) must be skipped
    COUNTER[0] += 1
    (DL / f"pgweb-{1800000000 + COUNTER[0]}.csv").write_text('j\n"{""chunk"" : ""probe"", ""rows"" : 0, ""md5"" : ""d41d8cd98f00b204e9800998ecf8427e""}"\n')
    out = grab("save", ok=False)
    results.append(("old-format file skipped", "older version" in out, ""))

    run_to_end("py9-s1")
    out = grab("status")
    results.append(("run completes + assembles", "complete, PASS" in out, [l for l in out.splitlines() if "py9-s1 " in l][0].strip()))

    # 4. compare every assembled table with what was loaded
    manifest = json.loads((UE / "py9-s1" / "manifest.json").read_text())
    bad = []
    for name, lines in expected.items():
        s, t = name.split(".", 1)
        got = [json.loads(l) for l in (UE / "py9-s1" / "raw" / s / f"{t}.jsonl").read_text(encoding="utf-8").split("\n") if l]
        if lines is None:
            if len(got) != 403 or sum(r == {"a": "dup", "b": 1} for r in got) != 3:
                bad.append(name)
            continue
        want = [json.loads(l) for l in lines]
        key = lambda r: json.dumps(r, sort_keys=True, ensure_ascii=False)
        if sorted(map(key, got)) != sorted(map(key, want)) or [list(r) for r in got[:1]] != [list(r) for r in want[:1]]:
            bad.append(name)
    results.append((f"all {len(expected)} tables identical to the source rows", not bad, bad[:5]))

    # 5. sizing bytes equal the bytes actually exported
    sizes = {}
    plan = json.loads((UE / "py9-s1" / "queries" / "plan.json").read_text())
    for p in plan:
        if p["kind"] == "size":
            for l in (UE / "py9-s1" / "chunks" / f"{p['id']}.jsonl").read_text().split("\n"):
                if l:
                    d = json.loads(l); sizes[d["t"]] = d["row_bytes"] + d["rows"] * (18 + len(d["t"]))
    actual = {}
    for p in plan:
        if p["kind"] in ("pack", "slice"):
            for l in (UE / "py9-s1" / "chunks" / f"{p['id']}.jsonl").read_text(encoding="utf-8").split("\n"):
                if l:
                    name = json.loads(l)["t"]; actual[name] = actual.get(name, 0) + len(l.encode("utf-8"))
    diff = [n for n in sizes if sizes[n] != actual.get(n, 0)]
    results.append(("sizing bytes match exported bytes", not diff, diff[:5]))
    results.append(("slices used on many tables", sum(p["kind"] == "slice" for p in plan) > 40,
                    f"{sum(p['kind'] == 'slice' for p in plan)} slice + {sum(p['kind'] == 'pack' for p in plan)} pack queries, {len(plan)} total"))
    results.append(("late-value report", any("gcal.gcal_events.start_ts" == x["column"] for x in manifest["values_after_clock"]),
                    [x["column"] for x in manifest["values_after_clock"]]))
    results.append(("fingerprint recorded", bool(info.get("env")) and manifest["database_fingerprint"] == info["env"], info.get("env")))

    print()
    for name, passed, detail in results:
        print(f"{'PASS' if passed else 'FAIL'}  {name}  {detail if detail else ''}")
    print("\nfinal status:\n" + grab("status"))
    return all(p for _, p, _ in results)


if __name__ == "__main__":
    if not (BIN / "initdb").exists() or not (REAL / "manifest.json").exists():
        sys.exit(f"SKIPPED: needs PostgreSQL binaries in {BIN} and a finished slice in {REAL}.")
    S.mkdir(parents=True, exist_ok=True)
    try:
        ok = main()
    finally:
        sh([str(BIN / "pg_ctl"), "-D", str(PGDATA), "stop", "-m", "fast"])
        for name in ("pgdata", "sock", "ue", "pg.log", "ddl.sql", "load.sql"):
            target = S / name
            shutil.rmtree(target, ignore_errors=True) if target.is_dir() else target.unlink(missing_ok=True)
        if not os.environ.get("GRAB_TEST_DIR"):
            shutil.rmtree(S, ignore_errors=True)
    print("ALL PASSED" if ok else "SOME CHECKS FAILED")
    sys.exit(0 if ok else 1)
