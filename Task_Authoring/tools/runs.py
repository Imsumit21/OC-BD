#!/usr/bin/env python3
"""Read a model run file (a pre-check or baseline trajectory). It never raises on a file's content.

    python3 -I Task_Authoring/tools/runs.py <trajectory.json> [--calls]

The format it knows is the one the earlier project's 258 real exports use: a JSON array of stream events,
"system/init" first, then "assistant" and "user" events with one content block each, a "result" event last.
PY-9 runs Fable 5.2 and GPT 6.2 Astra; no PY-9 export had been seen when this was written. A Fable export
should have this shape. An Astra export may not, so two common other shapes are also read (a list of chat
messages with tool_calls, and function_call / function_call_output items) and marked as unverified;
anything else is returned as state "unknown_format" with what the file does hold. A third shape is read
because a real PY-9 pre-check file came in it (task2, 2026-12-09): thread/turn/item events with
mcp_tool_call, command_execution and agent_message items. It names no model, so the run is left
unattributed and flagged for the user to confirm.

What it returns
  state     completed | errored | empty | invalid_json | unknown_format    (an empty file is an errored run;
            invalid JSON is a broken download: download it again)
  model     as the file labels it, with any "[...]" suffix removed, and its family: fable | astra | other
  calls     every tool call in order: number, tool, service, arguments, the result as text, error, failed
            (a call fails when the result carries is_error, or its unpacked content says ok: false or error)
  writes    the calls whose tool changes something (send, post, create, update, …)
  final     the last text the run addressed to the user
  flags     things that make a run unusable or suspect: a model fallback, context compaction, a call with no
            result, server errors, results too large to return, more than one result event

The export does not carry the user prompt, the persona or the attempt id; a run is tied to a task by the
records its calls returned, never by its file name.
"""

import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import norm  # noqa: E402

SERVICES = ("gmail", "slack", "gdrive", "gdocs", "gsheets", "gcal", "contacts", "github", "linear", "notion")
# Verbs that change something, fitted to the 313 tool names of the PY-9 catalogue (tests/test_runs.py pins both sides).
# "draft" is not one: gmail_get_draft reads; create_draft, send_draft and update_draft are caught by their verbs.
WRITE = re.compile(r"(?:^|_)(send|post|create|update|edit|delete|add|reply|share|upload|append|insert|move|rename|set|write|comment|merge|"
                   r"close|assign|remove|archive|schedule|invite|batch_update|modify|patch|put|forward|trash|untrash|restore|copy|clear|"
                   r"import|respond|fork|push|request_reviewers|retire)(?:_|$)")
READS_FIRST = ("get", "list", "search", "read", "query", "retrieve", "submit", "compare")
SERVER_ERROR = re.compile(r"\b(50[0234]|429)\b|internal server error|bad gateway|gateway timeout|service unavailable|traceback \(most recent|"
                          r"no_attachment_root_configured|connection (?:reset|refused)|timed? ?out|"
                          r"^\s*error executing tool [\w.-]+:\s*$", re.I)   # an empty failure: seen on PY-9 Drive outages (task2)
DENIAL = re.compile(r"\b(40[13]|permission[_ ]denied|forbidden|not_in_channel|access denied|not authorized)\b", re.I)
TOO_LARGE = re.compile(r"exceeds maximum allowed tokens|output has been saved to", re.I)


def unpack(content):
    """A tool result as plain text: nested JSON strings ({"result": "{...}"}) are opened, lists of blocks joined."""
    for _ in range(4):
        if isinstance(content, list):
            content = "\n".join(str(b.get("text", b.get("content", b))) if isinstance(b, dict) else str(b) for b in content)
        if isinstance(content, dict):
            content = content.get("result", content.get("content", content.get("output", json.dumps(content, ensure_ascii=False))))
            continue
        if isinstance(content, str) and content[:1] in "{[":
            try:
                inner = json.loads(content)
            except ValueError:
                break
            if isinstance(inner, dict) and set(inner) <= {"result", "content", "structuredContent", "output"}:
                content = inner
                continue
        break
    return content if isinstance(content, str) else json.dumps(content, ensure_ascii=False)


def searchable(text, depth=3):
    """A result's text as a reader sees it: when it is JSON, its strings joined, so an escaped line break or quote
    inside a value does not hide a sentence. Text that is not JSON is returned as it is."""
    if not isinstance(text, str) or text[:1] not in "{[" or depth == 0:
        return text if isinstance(text, str) else ""
    try:
        data = json.loads(text)
    except ValueError:
        return text
    parts = []

    def walk(node):
        if isinstance(node, dict):
            for name, value in node.items():
                parts.append(str(name))
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
        elif isinstance(node, str):
            parts.append(searchable(node, depth - 1))
        elif node is not None:
            parts.append(str(node))

    walk(data)
    return " ".join(parts)


def _in_band_failure(text):
    head = text[:600]
    return bool(re.search(r'"ok"\s*:\s*false|"error"\s*:\s*["{]|^\s*Error:', head))


def tool_parts(name):
    """'mcp__hg__slack_search_messages' -> ('slack_search_messages', 'slack')"""
    short = name.split("__")[-1] if name.startswith("mcp__") else name
    service = next((s for s in SERVICES if short.lower().startswith(s + "_") or f"__{s}__" in name.lower()), None)
    return short, service


def is_write(tool, service):
    """True when the tool changes something. A name that starts with a read verb reads, whatever follows
    (github_get_pull_request, gmail_get_draft, slack_list_scheduled_messages)."""
    if not service:
        return False
    action = tool.lower()[len(service) + 1:] if tool.lower().startswith(service + "_") else tool.lower()
    return action.split("_")[0] not in READS_FIRST and bool(WRITE.search(action))


def family(model):
    low = (model or "").lower()
    return "fable" if "fable" in low else "astra" if ("astra" in low or "gpt" in low) else "other"


def _blank(path, size):
    return {"file": str(path), "bytes": size, "state": None, "reason": None, "format": None, "model": None, "family": "other", "models_seen": [],
            "version": None, "started": None, "ended": None, "turns": None, "calls": [], "writes": [], "final": None, "flags": [], "result": {}}


def _finish(run, calls, texts):
    for n, call in enumerate(calls, 1):
        call["n"] = n
        call["tool"], call["service"] = tool_parts(call.pop("name"))
        text = call.get("result_text")
        call["failed"] = bool(call.get("error")) or (text is not None and _in_band_failure(text))
        call["write"] = is_write(call["tool"], call["service"])
        if text is None:
            run["flags"].append(f"call {n} ({call['tool']}) has no result")
        elif TOO_LARGE.search(text[:400]):
            run["flags"].append(f"call {n} ({call['tool']}) returned more than the run could read; its content is not in the export")
        elif call["failed"] and SERVER_ERROR.search(text[:600]):
            call["server_error"] = True
        elif call["failed"] and DENIAL.search(text[:600]):
            call["denied"] = True
    run["calls"] = calls
    run["writes"] = [c for c in calls if c["write"] and not c["failed"]]
    run["final"] = texts[-1] if texts else None
    return run


def _stream(events, run):
    """The stream-event export. -> run"""
    run["format"] = "stream events"
    calls, by_id, texts, models = [], {}, [], []
    results = [e for e in events if isinstance(e, dict) and e.get("type") == "result"]
    init = next((e for e in events if isinstance(e, dict) and e.get("type") == "system" and e.get("subtype") == "init"), {})
    run["version"] = init.get("claude_code_version")
    model = init.get("model")
    for event in events:
        if not isinstance(event, dict):
            continue
        kind = event.get("type")
        if kind == "system":
            subtype = event.get("subtype")
            if subtype == "compact_boundary":
                run["flags"].append("the context was compacted during the run")
            elif subtype == "model_refusal_fallback":
                run["flags"].append(f"a fallback model took over ({event.get('original_model')} → {event.get('fallback_model')}): the run is mixed-model")
            continue
        message = event.get("message") or {}
        main = event.get("parent_tool_use_id") is None
        stamp = event.get("timestamp")
        if stamp:
            run["started"] = run["started"] or stamp
            run["ended"] = stamp
        if kind == "assistant":
            label = message.get("model")
            if label and label != "<synthetic>" and label not in models:
                models.append(label)
            for block in message.get("content") or []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    call = {"name": str(block.get("name")), "input": block.get("input"), "result_text": None, "error": False, "main": main,
                            "at": stamp}
                    by_id[block.get("id")] = call
                    calls.append(call)
                elif block.get("type") == "text" and main and str(block.get("text", "")).strip():
                    texts.append(block["text"])
        elif kind == "user":
            for block in message.get("content") or [] if isinstance(message.get("content"), list) else []:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    call = by_id.get(block.get("tool_use_id"))
                    if call is not None:
                        call["result_text"] = unpack(block.get("content"))
                        call["error"] = bool(block.get("is_error"))
    run["models_seen"] = models
    run["model"] = re.sub(r"\[[^\]]*\]$", "", model or (models[0] if models else "") or "") or None
    run["family"] = family(run["model"])
    if len({re.sub(r"\[[^\]]*\]$", "", m) for m in models}) > 1:
        run["flags"].append(f"more than one model answered: {', '.join(models)}")
    if not results:
        run.update(state="errored", reason="the file has no final result event: the run did not finish or the export is cut short")
    else:
        last = results[-1]
        run["result"] = {k: last.get(k) for k in ("subtype", "is_error", "terminal_reason", "stop_reason", "num_turns", "duration_ms", "total_cost_usd")}
        run["turns"] = last.get("num_turns")
        if last.get("is_error") or last.get("subtype") != "success":
            run.update(state="errored", reason=f"the result event says {last.get('subtype')} (is_error {last.get('is_error')})")
        else:
            run["state"] = "completed"
        if len(results) > 1:
            run["flags"].append(f"{len(results)} result events; the last one was used")
        if isinstance(last.get("result"), str) and last["result"].strip():
            texts.append(last["result"])
    return _finish(run, [c for c in calls], texts)


def _chat(items, run):
    """Chat-message and function-call shapes. Unverified against any real export. -> run or None"""
    calls, by_id, texts, seen = [], {}, [], False
    for item in items:
        if not isinstance(item, dict):
            continue
        for tool_call in item.get("tool_calls") or []:
            function = tool_call.get("function") or {}
            arguments = function.get("arguments")
            call = {"name": str(function.get("name")), "input": json.loads(arguments) if isinstance(arguments, str) and arguments[:1] == "{" else arguments,
                    "result_text": None, "error": False, "main": True, "at": None}
            by_id[tool_call.get("id")] = call
            calls.append(call)
            seen = True
        kind = item.get("type")
        if kind == "function_call":
            arguments = item.get("arguments")
            call = {"name": str(item.get("name")), "input": json.loads(arguments) if isinstance(arguments, str) and arguments[:1] == "{" else arguments,
                    "result_text": None, "error": False, "main": True, "at": None}
            by_id[item.get("call_id") or item.get("id")] = call
            calls.append(call)
            seen = True
        elif kind == "function_call_output" or item.get("role") == "tool":
            call = by_id.get(item.get("call_id") or item.get("tool_call_id"))
            if call is not None:
                call["result_text"] = unpack(item.get("output", item.get("content")))
        elif item.get("role") == "assistant" and isinstance(item.get("content"), str) and item["content"].strip():
            texts.append(item["content"])
        if item.get("model") and not run["model"]:
            run["model"] = str(item["model"])
    if not seen:
        return None
    run.update(format="chat messages or function calls (unverified shape)", state="completed", family=family(run["model"]),
               models_seen=[run["model"]] if run["model"] else [])
    run["flags"].append("this file is not in the export shape the reader was built on; check its numbers against the file")
    return _finish(run, calls, texts)


ITEM_EVENTS = ("thread.started", "turn.started", "item.started", "item.completed", "turn.completed", "turn.failed")


def _items(events, run):
    """The thread/turn/item event export: thread.started, turn.started, item.started and item.completed (items of
    type mcp_tool_call, command_execution, agent_message), turn.completed, agentenv.usage. Seen first on a PY-9
    pre-check run on 2026-12-09 (task2). It names no model; the run is left unattributed for the user to confirm.

    A turn can fail on the provider ("rate limit exceeded ... retry the request") and the harness then starts the
    same thread again (thread.started with the same thread_id), which carries on with what was already done. Both
    GPT 6.2 Astra baseline runs of task5 (2026-12-15) did that and ended on turn.completed with a final reply; the
    verifier graded them. Such a run counts as finished, with a flag saying so; a run whose last turn failed, or
    whose failed turn was not resumed in the same thread, has not finished. An "error" event on its own is a
    reconnect notice, not a failed turn.
    -> run"""
    run["format"] = "thread/turn/item events"
    calls, by_id, texts = [], {}, []
    turns_done = turns_failed = resumed = notices = 0
    last_turn, threads, failure, segment = None, set(), None, 0
    for event in events:
        if not isinstance(event, dict):
            continue
        kind, stamp = event.get("type"), event.get("timestamp")
        if stamp:
            run["started"] = run["started"] or stamp
            run["ended"] = stamp
        if kind == "thread.started":
            if last_turn == "failed" and event.get("thread_id") in threads:
                resumed += 1
            threads.add(event.get("thread_id"))
            segment += 1                                       # a resumed thread numbers its items from item_0 again
        elif kind == "turn.completed":
            turns_done += 1
            last_turn = "completed"
        elif kind == "turn.failed":
            turns_failed += 1
            last_turn = "failed"
            error = event.get("error")
            failure = failure or str((error.get("message") if isinstance(error, dict) else error) or event.get("message") or "")
        elif kind == "error":
            notices += 1
        elif kind == "agentenv.usage" and isinstance(event.get("model_requests"), int):
            run["turns"] = event["model_requests"]
        for key in ("model", "model_name"):
            if isinstance(event.get(key), str) and not run["model"]:
                run["model"] = event[key]
        item = event.get("item")
        if kind not in ("item.started", "item.completed") or not isinstance(item, dict):
            continue
        what = item.get("type")
        if what == "agent_message":
            if kind == "item.completed" and str(item.get("text", "")).strip():
                texts.append(item["text"])
            continue
        if what not in ("mcp_tool_call", "command_execution"):
            continue
        call = by_id.get((segment, item.get("id")))
        if call is None:
            name = str(item.get("tool")) if what == "mcp_tool_call" else "command_execution"
            arguments = item.get("arguments") if what == "mcp_tool_call" else {"command": item.get("command")}
            call = {"name": name, "input": arguments, "result_text": None, "error": False, "main": True, "at": stamp}
            by_id[(segment, item.get("id"))] = call
            calls.append(call)
        if kind != "item.completed":
            continue
        if what == "mcp_tool_call":
            error = item.get("error")
            if error:
                call["result_text"] = error.get("message", json.dumps(error)) if isinstance(error, dict) else str(error)
                call["error"] = True
            elif item.get("result") is not None:
                call["result_text"] = unpack(item["result"])
            call["error"] = call["error"] or item.get("status") == "failed"
        else:
            call["result_text"] = str(item.get("aggregated_output") or "")
            call["error"] = item.get("exit_code") not in (0, None)
    run["model"] = re.sub(r"\[[^\]]*\]$", "", run["model"]) if run["model"] else None
    run["family"] = family(run["model"])
    run["models_seen"] = [run["model"]] if run["model"] else []
    if not run["model"]:
        run["flags"].append("the file names no model; confirm which pre-check run this is")
    if not turns_done or last_turn != "completed" or resumed < turns_failed:
        run.update(state="errored", reason="the file has no turn.completed event, or a turn failed: the run did not finish")
    else:
        run["state"] = "completed"
        if turns_failed:
            run["flags"].append(f"{turns_failed} turn(s) failed on the provider ({failure[:110]}) and the run resumed in the same thread each time "
                                f"before it finished ({notices} reconnect notice(s)): confirm in the portal that it counts as a completed rollout")
    return _finish(run, calls, texts)


def load(path):
    """-> run dict (see the module text). Never raises on content."""
    path = Path(path)
    size = path.stat().st_size if path.is_file() else 0
    run = _blank(path, size)
    if size == 0:
        run.update(state="empty", reason="the file is empty: an errored rollout is exported as an empty file")
        return run
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except ValueError as problem:
        run.update(state="invalid_json", reason=f"not valid JSON ({str(problem)[:80]}): a cut-short download; download it again")
        return run
    try:
        if isinstance(data, list) and any(isinstance(e, dict) and e.get("type") in ("system", "assistant", "result") for e in data[:5]):
            return _stream(data, run)
        if isinstance(data, list) and any(isinstance(e, dict) and e.get("type") in ITEM_EVENTS for e in data[:5]):
            return _items(data, run)
        items = data if isinstance(data, list) else next((data[k] for k in ("events", "messages", "trajectory", "steps", "items", "output")
                                                           if isinstance(data, dict) and isinstance(data.get(k), list)), None)
        if isinstance(data, dict):
            run["model"] = data.get("model") if isinstance(data.get("model"), str) else None
            if isinstance(items, list) and any(isinstance(e, dict) and e.get("type") in ("system", "assistant", "result") for e in items[:5]):
                return _stream(items, run)
        found = _chat(items, run) if isinstance(items, list) else None
        if found:
            return found
        keys = sorted(data)[:12] if isinstance(data, dict) else f"a list of {len(data)} items" if isinstance(data, list) else type(data).__name__
        run.update(state="unknown_format", reason=f"JSON, but not a run export this reader knows; it holds {keys}")
    except Exception as problem:                      # a reader bug must not hide the file
        run.update(state="unknown_format", reason=f"the reader stopped on this file ({type(problem).__name__}: {problem})")
    return run


def first_seen(run, needles):
    """For each needle (a record id or a stretch of its text): the number of the first call whose result held it, or None.

    A needle is compared with whitespace collapsed and case folded, so a line break in a result does not hide it."""
    out = {}
    wanted = {name: [norm(str(n)).casefold() for n in (values if isinstance(values, (list, tuple)) else [values]) if n] for name, values in needles.items()}
    remaining = set(wanted)
    for call in run["calls"]:
        if not remaining:
            break
        text = norm(searchable(call.get("result_text") or "")).casefold()
        if not text:
            continue
        for name in list(remaining):
            if any(n and n in text for n in wanted[name]):
                out[name] = call["n"]
                remaining.discard(name)
    for name in remaining:
        out[name] = None
    return out


def summary(run):
    by_service = {}
    for call in run["calls"]:
        by_service[call["service"] or "other"] = by_service.get(call["service"] or "other", 0) + 1
    return {"state": run["state"], "model": run["model"], "family": run["family"], "calls": len(run["calls"]), "by_service": by_service,
            "failed_calls": sum(1 for c in run["calls"] if c["failed"]), "server_errors": sum(1 for c in run["calls"] if c.get("server_error")),
            "denials": sum(1 for c in run["calls"] if c.get("denied")), "writes": len(run["writes"]), "turns": run["turns"], "flags": run["flags"]}


def main(argv):
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) != 1 or not Path(paths[0]).is_file():
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    run = load(paths[0])
    print(json.dumps(summary(run), indent=1, ensure_ascii=False))
    if run["reason"]:
        print("reason:", run["reason"])
    if "--calls" in argv:
        for call in run["calls"]:
            mark = "W" if call["write"] else " "
            print(f"{call['n']:>4} {mark} {'FAILED ' if call['failed'] else ''}{call['tool']}  {json.dumps(call['input'], ensure_ascii=False)[:110]}")
    if run["final"]:
        print("final:", norm(run["final"])[:300])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
