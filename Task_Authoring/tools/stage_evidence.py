#!/usr/bin/env python3
"""/stage-evidence: content-addressed, immutable attestations of a task's stage checks (port plan, Phase 1).

    python3 -I Task_Authoring/tools/stage_evidence.py <label> <stage> [make|validate|show] [--json]

Records live at Working_Files/stage_evidence/<evidence_id>.json with an index.json. `make` snapshots
the stage's latest check record (Working_Files/checks/<stage>.json) plus the sha256 of exactly the
files the stage's portal review covers (the gate's re-run cascade), and the record's file name is
the sha256 of its own body: any later edit to the record is visible as a mismatch. Identity is the
task label and attempt id, never a path, so a record survives /task-archive and machine moves.

`validate` reports, per stage: current (a record's file hashes equal the bytes on disk, for exactly
the review's files), stale (records exist, none current), corrupt (a record file no longer hashes to
its name), or none. Staleness is hash-only, never mtime.

`role-review` records who reviewed the stage in `Working_Files/00_Authoring_Evidence.json`: the
Self-review file, hashed, with the decision-map records it had to cover and the artifact's hash.

Rule H (plans/OC_Machinery_Port.md): this is a second channel beside Working_Files/checks/*.json;
the hash gate in gate.py stays the source of truth. gate.py reads these records as plain JSON and
only ever adds fields and WARN lines from them; nothing here decides a pass.

Stages are the review names: injection, prompt, hardness, oe, rubric.
Exit: 0 when make/validate/show ran; 2 when refused (no task, unknown stage, no check to attest).
"""

import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate  # noqa: E402
import taskfiles  # noqa: E402
from common import TASKS, manifest_digest, now_utc, read_json, sha256_bytes, sha256_file, write_json_atomic  # noqa: E402

FOLDER = "Working_Files/stage_evidence"
INDEX = "index.json"
SCHEMA = 1
# review name -> the local check stage that prepares it (same table gate.py uses)
REVIEW_STAGE = {review: stage for review, stage, _depends, _own in gate.REVIEWS}
REVIEW_DEPENDS = {review: depends for review, _stage, depends, _own in gate.REVIEWS}
STAGES = tuple(REVIEW_STAGE)


class EvidenceProblem(Exception):
    """The task, the stage or the check record is not there to attest."""


def evidence_dir(task_dir):
    return Path(task_dir) / FOLDER


def body_of(label, attempt_id, stage, made_at, check, files):
    """The canonical record body. Every field is part of the evidence id."""
    return {"schema": SCHEMA, "kind": "stage-evidence-v1", "label": label, "attempt_id": attempt_id,
            "stage": stage, "made_at": made_at,
            "check": {"stage": check["stage"], "verdict": check["verdict"], "predicts": check.get("predicts"),
                      "at": check.get("at"), "checks": sorted({f["check"] for f in check.get("findings", [])})},
            "files": files, "files_digest": manifest_digest(files)}


def evidence_id(body):
    """The record's address: the sha256 of its own canonical body."""
    return sha256_bytes(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def on_disk(task_dir, stage):
    """sha256 of exactly the files this stage's review covers, or None while one is empty/absent."""
    return {name: sha256_file(Path(task_dir) / name) if (Path(task_dir) / name).is_file() else None
            for name in REVIEW_DEPENDS[stage]}


def make(label, stage, tasks_dir=TASKS):
    """Attest the stage's latest local check. -> (body, evidence_id)."""
    if stage not in STAGES:
        raise EvidenceProblem(f"'{stage}' is not a review stage; stages are: {', '.join(STAGES)}")
    task_dir, context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    check = taskfiles.load_check(task_dir, REVIEW_STAGE[stage])
    if not check:
        raise EvidenceProblem(f"{label}: no check record for /{stage} yet; run the stage's local check first")
    attempt = (context.get("assignment") or {}).get("attempt_id") or None
    body = body_of(label, attempt, stage, now_utc(), check, on_disk(task_dir, stage))
    eid = evidence_id(body)
    folder = evidence_dir(task_dir)
    write_json_atomic(folder / f"{eid}.json", body)
    _update_index(folder, stage, eid, body["made_at"], check["verdict"])
    return body, eid


def _update_index(folder, stage, eid, made_at, verdict):
    path = folder / INDEX
    try:
        import fcntl
    except ImportError:
        fcntl = None
    lock = None
    if fcntl is not None:
        lock = open(path.parent / ".index.lock", "a+", encoding="utf-8")     # lock the lockfile, never the index
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        except OSError:
            lock.close()
            lock = None
    try:
        index = read_json(path) if path.is_file() else {"schema": SCHEMA, "entries": []}
        index["entries"] = [e for e in index.get("entries", []) if e.get("evidence_id") != eid]
        index["entries"].append({"stage": stage, "evidence_id": eid, "made_at": made_at, "verdict": verdict})
        write_json_atomic(path, index)
    finally:
        if lock is not None:
            try:
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass
            lock.close()


def records(task_dir):
    """Every evidence record, with its body and a corrupt flag. -> (entries, corrupt)."""
    folder = evidence_dir(task_dir)
    path = folder / INDEX
    if not path.is_file():
        return [], []
    index = read_json(path)
    found, corrupt = [], []
    for entry in index.get("entries", []):
        record = folder / f"{entry.get('evidence_id')}.json"
        if not record.is_file():
            corrupt.append({"evidence_id": entry.get("evidence_id"), "why": "record file missing"})
            continue
        body = read_json(record)
        if evidence_id(body) != record.name[:64]:
            corrupt.append({"evidence_id": record.name[:64], "why": "body no longer hashes to the file name"})
            continue
        found.append(body)
    return found, corrupt


def current_record(task_dir, stage, disk=None):
    """The record whose files equal the bytes on disk for exactly this review's files, or None."""
    disk = on_disk(task_dir, stage) if disk is None else disk
    for body in records(task_dir)[0]:
        if body.get("stage") == stage and body.get("files") == disk:
            return body
    return None


def validate(label, tasks_dir=TASKS):
    """Per stage: current / stale / corrupt / none, from records and disk bytes only."""
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    folder = evidence_dir(task_dir)
    path = folder / INDEX
    out = []
    if not path.is_file():
        return [{"stage": stage, "state": "none", "records": 0, "evidence_id": None} for stage in STAGES]
    index = read_json(path)
    found, corrupt = records(task_dir)
    corrupt_ids = {c["evidence_id"] for c in corrupt}
    for stage in STAGES:
        entries = [e for e in index.get("entries", []) if e.get("stage") == stage]
        disk = on_disk(task_dir, stage)
        current = next((b for b in found if b.get("stage") == stage and b.get("files") == disk), None)
        state = ("corrupt" if any(e.get("evidence_id") in corrupt_ids for e in entries) else
                 "current" if current else "stale" if entries else "none")
        out.append({"stage": stage, "state": state, "records": len(entries),
                    "evidence_id": evidence_id(current) if current else None})
    return out


def show(label, stage, tasks_dir=TASKS):
    task_dir, _context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    mine = [b for b in records(task_dir)[0] if b.get("stage") == stage]
    return sorted(mine, key=lambda b: b.get("made_at", ""))


EVIDENCE_FILE = "Working_Files/00_Authoring_Evidence.json"


def role_review(label, stage, reviewer, tasks_dir=TASKS):
    """Record who reviewed the stage, against which bytes: the Self-review file, hashed, with the
    decision-map records it had to cover. -> the updated store."""
    if stage not in STAGES:
        raise EvidenceProblem(f"'{stage}' is not a review stage; stages are: {', '.join(STAGES)}")
    task_dir, context = taskfiles.open_task(label, tasks_dir, need_ready=False)
    self_review = Path(task_dir) / "Working_Files/self_review" / f"{stage}.md"
    if not self_review.is_file():
        raise EvidenceProblem(f"{label}: no Self-review for /{stage} yet; write Working_Files/self_review/{stage}.md first")
    listed, problems = taskfiles.records(task_dir)
    source_ids = [f"{r['table']} {r['id']}" for r in listed]
    own = next(name for review, _s, _d, name in gate.REVIEWS if review == stage)
    artifact = Path(task_dir) / own if own else None
    store_path = Path(task_dir) / EVIDENCE_FILE
    store = read_json(store_path) if store_path.is_file() else {"spec_version": 1, "role_reviews": {}}
    store["role_reviews"][stage] = {
        "reviewer": reviewer, "made_at": now_utc(),
        "rationale_file": str(self_review.relative_to(task_dir)),
        "rationale_hash": sha256_file(self_review),
        "artifact": own, "artifact_hash": sha256_file(artifact) if artifact and artifact.is_file() else None,
        "source_ids": source_ids, "decision_map_problems": problems,
    }
    write_json_atomic(store_path, store)
    return store


def run(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) < 2 or len(args) > 3 or args[1] not in STAGES:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    label, stage = args[0], args[1]
    action = args[2] if len(args) == 3 else "make"
    try:
        if action == "make":
            body, eid = make(label, stage)
            print(json.dumps({"stage": stage, "evidence_id": eid, "verdict": body["check"]["verdict"],
                              "made_at": body["made_at"]}, indent=1, ensure_ascii=False) if "--json" in argv else
                  f"{stage}: attested {eid[:12]} ({body['check']['verdict']}, {len(body['files'])} files)")
        elif action == "validate":
            states = validate(label)
            print(json.dumps(states, indent=1, ensure_ascii=False) if "--json" in argv else
                  "\n".join(f"{v['stage']:<10} {v['state']}" + (f"  {v['evidence_id'][:12]}" if v["evidence_id"] else "")
                            for v in states))
        elif action == "show":
            for body in show(label, stage):
                print(json.dumps(body, indent=1, ensure_ascii=False) if "--json" in argv else
                      f"{body['evidence_id']}  {body['made_at']}  {body['check']['verdict']}")
        elif action == "role-review":
            reviewer = argv[argv.index("--reviewer") + 1] if "--reviewer" in argv[:-1] else "the contributor"
            store = role_review(label, stage, reviewer)
            entry = store["role_reviews"][stage]
            print(json.dumps(entry, indent=1, ensure_ascii=False) if "--json" in argv else
                  f"role review recorded for /{stage}: {entry['reviewer']}, {len(entry['source_ids'])} record(s), "
                  f"artifact {entry['artifact']} {entry['artifact_hash'][:12]}")
        else:
            print(f"unknown action '{action}'; actions are make, validate, show, role-review", file=sys.stderr)
            return 2
    except EvidenceProblem as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    except taskfiles.TaskProblem as problem:
        print(f"STOP: {problem}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
