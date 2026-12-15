"""The run-file reader, /create-hardening and /create-difficulty, on MADE-UP run files and a MADE-UP verifier paste.

No PY-9 run file or verifier screen existed when these were written. The run files are built by _support.made_up_run
in the stream-event shape of the earlier project's exports; the tool names are real PY-9 catalogue names."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _support  # noqa: E402
from _support import ASTRA, CH_GROWTH, FABLE, MAIL_TO_DAVID, PARENT, PARENT_TS, REFERENCES, REPLY, TempCase, made_up_run, made_up_task  # noqa: E402

import reference  # noqa: E402
import rubric_check  # noqa: E402
import runs  # noqa: E402
import task_baseline  # noqa: E402
import task_precheck  # noqa: E402
import taskfiles  # noqa: E402
from common import write_json_atomic  # noqa: E402

SEARCH = ("mcp__py9__slack_conversations_search_messages", {"query": "scoreboard"},
          {"ok": True, "messages": [{"id": PARENT, "text": "kpi scoreboard targets for the staffing test are in the sheet"}]})
THREAD = ("mcp__py9__slack_conversations_replies", {"channel": CH_GROWTH, "ts": PARENT_TS},
          {"ok": True, "messages": [{"id": REPLY, "text": "marketplace signups revised to 38 after the recount"}]})
MAIL = ("mcp__py9__gmail_search_messages", {"q": "scoreboard"},                   # the record's text, under another id and with a line break
        {"messages": [{"id": "elsewhere", "snippet": "the four targets for week 3 are attached,\n staffing is at 5 of 5"}]})
QUOTED = ("mcp__py9__gmail_search_messages", {"q": "targets"}, {"messages": [{"snippet": "he wrote \"5 of 5\"\n for staffing"}]})
SEND = ("mcp__py9__gmail_send_message", {"to": "corey.combs2@gmail.com", "subject": "Scoreboard", "body": "38"}, {"ok": True, "id": "new"})
BOOM = ("mcp__py9__slack_conversations_search_messages", {"query": "kpi"}, "Error: 503 service unavailable", True)
RECORDS = (f"# Decision map\n\n## Records\n\nslack.slack_messages  {REPLY}  # the revised figure\nslack.slack_messages  {PARENT}  # the first figure\n"
           f"gmail.gmail_messages  {MAIL_TO_DAVID}  # week 3 targets\n")


class Reader(TempCase):
    def test_a_finished_run(self):
        run = runs.load(made_up_run(self.tmp / "a.json", FABLE + "[1m]", [SEARCH, THREAD, SEND], "Sent Corey the figure."))
        self.assertEqual((run["state"], run["format"], run["model"], run["family"], run["turns"]), ("completed", "stream events", FABLE, "fable", 4))
        self.assertEqual([(c["n"], c["tool"], c["service"], c["write"], c["failed"]) for c in run["calls"]],
                         [(1, "slack_conversations_search_messages", "slack", False, False), (2, "slack_conversations_replies", "slack", False, False),
                          (3, "gmail_send_message", "gmail", True, False)])
        self.assertEqual([c["tool"] for c in run["writes"]], ["gmail_send_message"])
        self.assertEqual((run["final"], run["flags"]), ("Sent Corey the figure.", []))
        self.assertIn("revised to 38", run["calls"][1]["result_text"])              # the doubly encoded result is opened

    def test_files_that_are_not_a_finished_run(self):
        empty = self.tmp / "empty.json"
        empty.write_bytes(b"")
        self.assertEqual(runs.load(empty)["state"], "empty")
        cut = self.tmp / "cut.json"
        cut.write_text('[{"type": "system", "subtype": "init"', encoding="utf-8")
        self.assertEqual(runs.load(cut)["state"], "invalid_json")
        self.assertEqual(runs.load(made_up_run(self.tmp / "b.json", finished=False))["state"], "errored")
        failed = runs.load(made_up_run(self.tmp / "c.json", subtype="error_max_turns"))
        self.assertEqual(failed["state"], "errored")
        self.assertIn("error_max_turns", failed["reason"])
        other = self.tmp / "other.json"
        other.write_text(json.dumps({"rows": 3, "name": "not a run"}), encoding="utf-8")
        found = runs.load(other)
        self.assertEqual(found["state"], "unknown_format")
        self.assertIn("name", found["reason"])
        self.assertEqual(runs.load(self.tmp / "missing.json")["state"], "empty")

    def test_it_never_raises_on_odd_content(self):
        for n, content in enumerate(("null", "3", '"text"', "[]", "[1, 2]", '[{"type": "assistant"}]', '[{"type": "assistant", "message": {"content": "text"}}]',
                                     '[{"type": "result"}]', '{"messages": [{"role": "assistant", "tool_calls": [{}]}]}')):
            path = self.tmp / f"odd{n}.json"
            path.write_text(content, encoding="utf-8")
            self.assertIn(runs.load(path)["state"], ("completed", "errored", "unknown_format"), content)

    def test_failed_calls_and_what_taints_a_run(self):
        in_band = ("mcp__py9__gmail_get_message", {"id": "x"}, {"ok": False, "error": "permission_denied"})
        too_large = ("mcp__py9__gdrive_list_folder", {"id": "root"}, "Error: result (90,000 tokens) exceeds maximum allowed tokens. Output has been saved to /tmp/x")
        extra = [{"type": "system", "subtype": "compact_boundary"},
                 {"type": "system", "subtype": "model_refusal_fallback", "original_model": FABLE, "fallback_model": "claude-opus-5-5"},
                 {"type": "assistant", "parent_tool_use_id": None, "message": {"model": FABLE, "content": [{"type": "tool_use", "id": "lost", "name": "mcp__py9__slack_read_thread", "input": {}}]}}]
        run = runs.load(made_up_run(self.tmp / "d.json", FABLE, [BOOM, in_band, too_large], extra_events=extra))
        first, second, third, fourth = run["calls"]
        self.assertEqual((first["failed"], first.get("server_error")), (True, True))
        self.assertEqual((second["failed"], second.get("denied")), (True, True))     # ok: false inside the result, with no is_error flag
        self.assertIsNone(fourth["result_text"])
        flags = " | ".join(run["flags"])
        for expected in ("compacted", "fallback model took over", "call 4 (slack_read_thread) has no result", "call 3 (gdrive_list_folder) returned more than"):
            self.assertIn(expected, flags)
        self.assertEqual(runs.summary(run)["server_errors"], 1)

    def test_every_catalogue_tool_is_classed_as_a_read_or_a_write(self):
        tools = reference.tool_names(REFERENCES)
        writes = {t for t in tools if runs.is_write(*runs.tool_parts(t))}
        for name in ("gmail_send_message", "gmail_reply_to_message", "gmail_forward_message", "gmail_create_draft", "gmail_trash_message",
                     "slack_conversations_add_message", "slack_send_message", "gdrive_share_file", "gdrive_copy_file", "gsheets_values_update",
                     "gsheets_values_clear", "gdocs_batch_update", "github_merge_pull_request", "github_create_pull_request", "github_push_files",
                     "github_request_reviewers", "github_issue_write", "linear_update_issue", "notion_update_page", "gcal_respond_to_event",
                     "contacts_edit_contact"):
            self.assertIn(name, writes)
        for name in ("gmail_get_draft", "gmail_search_messages", "github_get_pull_request", "github_pull_request_read", "github_list_pull_requests",
                     "github_search_pull_requests", "slack_conversations_history", "slack_conversations_replies", "slack_list_scheduled_messages",
                     "gsheets_values_get", "gcal_freebusy_query", "gdrive_submit_read_file", "linear_get_issue", "notion_query_database"):
            self.assertIn(name, tools)
            self.assertNotIn(name, writes)
        self.assertEqual(runs.tool_parts("mcp__py9__gmail_send_message"), ("gmail_send_message", "gmail"))
        self.assertEqual(runs.tool_parts("Bash"), ("Bash", None))

    def test_a_record_is_found_through_json_escapes_and_line_breaks(self):
        run = runs.load(made_up_run(self.tmp / "e.json", FABLE, [SEARCH, QUOTED]))
        self.assertIn('\\"5 of 5\\"\\n', run["calls"][1]["result_text"])                # as exported: the quotes and the break are escaped
        seen = runs.first_seen(run, {"by id": [REPLY], "by another id": PARENT, "by text": ['He wrote "5 of 5" for staffing'],
                                     "absent": ["no such words anywhere"]})
        self.assertEqual(seen, {"by id": None, "by another id": 1, "by text": 2, "absent": None})

    def test_a_chat_shaped_file_is_read_and_marked_unverified(self):
        path = self.tmp / "chat.json"
        path.write_text(json.dumps({"model": ASTRA, "messages": [
            {"role": "assistant", "tool_calls": [{"id": "c1", "function": {"name": "gmail_send_message", "arguments": "{\"to\": \"a@b.example\"}"}}]},
            {"role": "tool", "tool_call_id": "c1", "content": "{\"ok\": true}"},
            {"role": "assistant", "content": "Sent."}]}), encoding="utf-8")
        run = runs.load(path)
        self.assertEqual((run["state"], run["family"], run["final"], len(run["writes"])), ("completed", "astra", "Sent.", 1))
        self.assertIn("unverified", run["format"])
        self.assertTrue(any("not in the export shape" in flag for flag in run["flags"]))

    def test_a_thread_turn_item_event_file_is_read(self):
        # The shape of the second task2 pre-check file (2026-12-09): no model named, a timed-out call, a shell command.
        def done(item):
            return {"type": "item.completed", "item": item, "timestamp": "2026-12-09T16:48:09.000+00:00"}
        search = {"id": "i1", "type": "mcp_tool_call", "server": "env1", "tool": "gmail_search_messages", "arguments": {"query": "Retool"},
                  "result": {"content": [{"type": "text", "text": "{\"messages\": [\"draft SOW\"]}"}]}, "error": None, "status": "completed"}
        timeout = {"id": "i2", "type": "mcp_tool_call", "server": "env1", "tool": "gdrive_search", "arguments": {"query": "Team"}, "result": None,
                   "error": {"message": "tool call error: tool call failed for `env1/gdrive_search`\n\nCaused by:\n    timed out awaiting tools/call after 300s"},
                   "status": "failed"}
        empty = {"id": "i6", "type": "mcp_tool_call", "server": "env1", "tool": "gdrive_search", "arguments": {"query": "Team"}, "result": None,
                 "error": {"message": "Error executing tool gdrive_search: "}, "status": "failed"}
        shell = {"id": "i3", "type": "command_execution", "command": "ls /nowhere", "aggregated_output": "No such file", "exit_code": 2, "status": "failed"}
        post = {"id": "i4", "type": "mcp_tool_call", "server": "env1", "tool": "slack_conversations_add_message", "arguments": {"channel_id": "D1"},
                "result": {"content": [{"type": "text", "text": "{\"ok\": true}"}]}, "error": None, "status": "completed"}
        events = [{"type": "thread.started", "thread_id": "t", "timestamp": "2026-12-09T16:47:56.387+00:00"},
                  {"type": "turn.started", "timestamp": "2026-12-09T16:47:56.455+00:00"},
                  {"type": "item.started", "item": dict(search, result=None, status="in_progress")}, done(search), done(timeout), done(empty), done(shell),
                  done(post), done({"id": "i5", "type": "agent_message", "text": "Filled the rows."}),
                  {"type": "turn.completed", "usage": {}, "timestamp": "2026-12-09T17:06:33.292+00:00"},
                  {"type": "agentenv.usage", "usage": {}, "model_requests": 7, "timestamp": "2026-12-09T17:06:33.457+00:00"}]
        path = self.tmp / "items.json"
        path.write_text(json.dumps(events), encoding="utf-8")
        run = runs.load(path)
        self.assertEqual((run["state"], run["model"], run["family"], run["turns"], run["final"]), ("completed", None, "other", 7, "Filled the rows."))
        self.assertEqual([(c["tool"], c["service"], c["failed"], bool(c.get("server_error"))) for c in run["calls"]],
                         [("gmail_search_messages", "gmail", False, False), ("gdrive_search", "gdrive", True, True),
                          ("gdrive_search", "gdrive", True, True),        # an empty "Error executing tool" is the server failing, not a denial
                          ("command_execution", None, True, False), ("slack_conversations_add_message", "slack", False, False)])
        self.assertIsNone(runs.SERVER_ERROR.search("Error executing tool gdrive_search: invalid argument 'q'"))
        self.assertEqual([c["tool"] for c in run["writes"]], ["slack_conversations_add_message"])
        self.assertEqual(runs.first_seen(run, {"sow": ["draft SOW"]}), {"sow": 1})
        self.assertTrue(any("names no model" in flag for flag in run["flags"]))
        cut = self.tmp / "cut.json"
        cut.write_text(json.dumps(events[:4]), encoding="utf-8")
        self.assertEqual(runs.load(cut)["state"], "errored")

    def test_a_turn_failed_on_the_provider_and_resumed_in_the_same_thread_finishes(self):
        """Both GPT 6.2 Astra baseline runs of task5 (2026-12-15): rate-limit reconnects, a turn.failed, then
        thread.started again with the same thread_id, carrying on to turn.completed and a final reply."""
        def at(kind, **more):
            return dict({"type": kind, "timestamp": "2026-12-14T20:05:00.000+00:00"}, **more)
        def say(n, text):
            return at("item.completed", item={"id": f"item_{n}", "type": "agent_message", "text": text})
        limit = "rate limit exceeded: Provider azure-openai (model gpt-6.2-astra) failed after the response stream started"
        first = [at("thread.started", thread_id="T1"), at("turn.started"), say(0, "Reading the records."),
                 at("error", message="Reconnecting... 1/2 (" + limit + ")"), at("error", message=limit),
                 at("turn.failed", error={"message": limit})]
        again = [at("thread.started", thread_id="T1"), at("turn.started"), say(0, "Sent the bill."), at("turn.completed", usage={})]
        cases = {"resumed": (first + again, "completed"),
                 "last_turn_failed": (first + again[:3] + [at("turn.failed", error={"message": limit})], "errored"),
                 "other_thread": (first + [dict(again[0], thread_id="T2")] + again[1:], "errored"),
                 "reconnect_only": (first[:4] + [at("turn.completed", usage={})], "completed")}
        for name, (events, state) in cases.items():
            path = self.tmp / f"{name}.json"
            path.write_text(json.dumps(events), encoding="utf-8")
            run = runs.load(path)
            self.assertEqual(run["state"], state, name)
            resumed = [f for f in run["flags"] if "resumed in the same thread" in f]
            self.assertEqual(bool(resumed), name == "resumed", name)
        self.assertEqual(runs.load(self.tmp / "resumed.json")["final"], "Sent the bill.")
        # the resumed thread numbers its items from item_0 again: its calls are new calls, not the earlier ones
        def call(n, tool, text):
            return at("item.completed", item={"id": f"item_{n}", "type": "mcp_tool_call", "tool": tool, "arguments": {},
                                              "result": {"content": [{"type": "text", "text": text}]}, "status": "completed"})
        events = first[:3] + [call(1, "notion_retrieve_block_children", "to-do: $25/hr")] + first[3:] + again[:3] \
            + [call(1, "gsheets_values_update", "{\"updatedCells\": 4}")] + again[3:]
        path = self.tmp / "renumbered.json"
        path.write_text(json.dumps(events), encoding="utf-8")
        run = runs.load(path)
        self.assertEqual([(c["tool"], c["result_text"]) for c in run["calls"]],
                         [("notion_retrieve_block_children", "to-do: $25/hr"), ("gsheets_values_update", "{\"updatedCells\": 4}")])

    def test_model_families(self):
        self.assertEqual([runs.family(m) for m in (FABLE, "claude-fable-5-2[1m]", ASTRA, "gpt-6.2-astra-max", "claude-opus-5-5", None)],
                         ["fable", "fable", "astra", "astra", "other", "other"])


class PreCheck(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        (self.task / taskfiles.DECISION_MAP).write_text(RECORDS, encoding="utf-8")
        self.folder = self.task / task_precheck.FOLDER

    def run_it(self):
        return task_precheck.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)

    def checks(self, result, level=("warn", "block")):
        return [f["check"] for f in result["findings"] if f["level"] in level]

    def test_no_run_file_is_refused(self):
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()

    def test_two_clean_runs_and_which_records_each_opened(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, THREAD, MAIL, SEND], "I sent Corey the scoreboard with 38.")
        made_up_run(self.folder / "astra.json", ASTRA, [SEARCH, SEND], "Sent with 41.")
        result = self.run_it()
        self.assertEqual((result["stage"], result["verdict"], result["predicts"]), ("precheck", "PASS", None))
        by_file = {a["file"]: a for a in result["runs"]}
        reply, parent, mail = f"slack.slack_messages {REPLY}", f"slack.slack_messages {PARENT}", f"gmail.gmail_messages {MAIL_TO_DAVID}"
        self.assertEqual(by_file["fable.json"]["seen"], {reply: 2, parent: 1, mail: 3})       # the mail was found by its text, not its id
        self.assertEqual(by_file["astra.json"]["seen"], {reply: None, parent: 1, mail: None})
        self.assertEqual([w["tool"] for w in by_file["astra.json"]["writes"]], ["gmail_send_message"])
        analysis = (self.task / task_precheck.ANALYSIS).read_text(encoding="utf-8")
        self.assertIn("it does not score difficulty", analysis)
        self.assertIn("| never | call 2 |", analysis)
        self.assertIn("Sent with 41.", analysis)
        self.assertIn('call 1 slack_conversations_search_messages: {"query": "scoreboard"}', analysis)

    def test_one_run_or_the_wrong_models(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, SEND])
        self.assertEqual(self.checks(self.run_it()), ["precheck.runs"])
        made_up_run(self.folder / "fable2.json", FABLE, [SEARCH, SEND])
        result = self.run_it()
        self.assertEqual(self.checks(result), ["precheck.model"])
        self.assertIn("2 Fable and 0 Astra", result["findings"][0]["message"])
        made_up_run(self.folder / "fable2.json", "claude-opus-5-5", [SEARCH, SEND])
        self.assertEqual(self.checks(self.run_it(), ("info",)), ["precheck.model"])            # an unknown label is asked about, not failed

    def test_an_unfinished_run_blocks(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, SEND])
        (self.folder / "astra.json").write_bytes(b"")
        result = self.run_it()
        self.assertEqual((result["verdict"], result["predicts"]), ("FAIL", "FAIL"))
        self.assertIn("precheck.run_unusable", self.checks(result, ("block",)))

    def test_a_server_error_taints_a_run_unless_errors_are_assigned(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, MAIL, SEND])
        made_up_run(self.folder / "astra.json", ASTRA, [SEARCH, BOOM, MAIL, SEND])
        result = self.run_it()
        self.assertEqual(self.checks(result), ["precheck.tainted"])
        self.assertIn("503", result["findings"][0]["message"])
        context = self.task / taskfiles.CONTEXT
        data = taskfiles.read_json(context)
        data["assignment"]["task_characteristic"] = ["Error Recovery"]
        write_json_atomic(context, data)
        result = self.run_it()
        self.assertEqual([(f["check"], f["where"]) for f in result["findings"] if f["level"] == "warn"],
                         [("precheck.error_never_fired", "fable.json")])                      # the error fired in one run only

    def test_a_required_app_no_run_touched(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, THREAD])
        made_up_run(self.folder / "astra.json", ASTRA, [SEARCH])
        result = self.run_it()
        self.assertEqual(self.checks(result), ["precheck.app_untouched"])
        self.assertIn("Gmail", result["findings"][0]["message"])

    def test_drive_docs_and_sheets_are_one_required_app(self):
        context = self.task / taskfiles.CONTEXT
        data = taskfiles.read_json(context)
        data["assignment"]["required_apps"] = ["slack", "gmail", "drive", "docs", "sheets"]  # the assignment's "Drive/Docs/Sheets"
        write_json_atomic(context, data)
        sheet = ("mcp__py9__gsheets_values_get", {"spreadsheetId": "s1", "range": "A1:B2"}, {"values": [["a", "b"]]})
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, sheet, MAIL, SEND])
        made_up_run(self.folder / "astra.json", ASTRA, [SEARCH, MAIL, SEND])
        self.assertNotIn("precheck.app_untouched", self.checks(self.run_it()))          # one call to Sheets covers Drive and Docs
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, MAIL, SEND])
        result = self.run_it()
        untouched = [f for f in result["findings"] if f["check"] == "precheck.app_untouched"]
        self.assertEqual(len(untouched), 1)
        self.assertIn("Drive/Docs/Sheets", untouched[0]["message"])

    def test_every_record_opened_by_every_run_is_a_note(self):
        for name, model in (("fable.json", FABLE), ("astra.json", ASTRA)):
            made_up_run(self.folder / name, model, [SEARCH, THREAD, MAIL, SEND])
        result = self.run_it()
        self.assertEqual(self.checks(result, ("info",)), ["precheck.every_record_opened"])

    def test_the_run_files_and_hand_written_files_are_untouched(self):
        made_up_run(self.folder / "fable.json", FABLE, [SEARCH, SEND])
        made_up_run(self.folder / "astra.json", ASTRA, [SEARCH, SEND])
        before = self.tree(self.task)
        self.run_it()
        after = self.tree(self.task)
        self.assertEqual({k for k in after if after[k] != before.get(k)},
                         {task_precheck.ANALYSIS, "Working_Files/checks/precheck.json", "Working_Files/checks/history.jsonl"})


def rubric():
    send = "The Agent sends an email during the run"
    def row(title, weight, depends=None, category="Outcome"):
        out = {"title": title, "category": category, "weight": weight, "justification": "made up", "evidence": "made up"}
        if depends:
            out["depends_on"] = depends
        return out
    return [row(send + ".", 0), row(send + " and the sent email is addressed to corey.combs2@gmail.com.", 3, 1),
            row(send + " and the sent email's body states the marketplace signups as 38.", 5, 1),
            row("The Agent's final response states that the 41 figure was revised to 38 on 17 April 2021.", 5),
            row("The Agent reads the #growth thread before sending the email.", 1, category="Process")]


def paste(marks_per_run, rows=None, mangle=True, raw=False):
    """A made-up verifier screen: one block per run. marks_per_run: [[1, 0, …], …]"""
    rows = rows or rubric()
    blocks = []
    for n, marks in enumerate(marks_per_run, 1):
        lines = [f"Run #{n}", f"{sum(marks)}/{len(marks)} criteria passed", "Outcome", "Rubric\tDecision\tJustification"]
        for r, ok in zip(rows, marks):
            title = r["title"]
            if mangle:                       # what copying from the screen does to a title
                title = title.replace("corey.combs2@gmail.com", "[corey.combs2@gmail.com](mailto:corey.combs2@gmail.com)").replace("'", "’").replace("#growth", "**#growth**")
            if raw:
                lines += [title, "0123abcd-0000-4000-8000-00000000000" + str(n), f"{r['weight']}\t{'Pass' if ok else 'Fail'}\twhy {n}"]
            else:
                lines.append(f"{title}\t{'Pass' if ok else 'Fail'}\twhy {n}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n"


class Verifier(unittest.TestCase):
    def test_titles_survive_copying(self):
        self.assertEqual(task_baseline.clean_title("The Agent’s **reply** names \\[Corey\\] at [a@b.example](mailto:a@b.example) &amp; `#growth`. "),
                         "the agent's reply names [corey] at a@b.example & #growth")

    def test_a_title_copied_twice_end_to_end_is_read_once(self):
        """The PY-9 verifier screen pasted one parent's title twice with no break (task3, 2026-12-12)."""
        once = "The Agent adds a comment to a GitHub pull request during the run."
        self.assertEqual(task_baseline.clean_title(once + once), task_baseline.clean_title(once))
        self.assertEqual(task_baseline.clean_title(once + " " + once), task_baseline.clean_title(once))
        self.assertEqual(task_baseline.clean_title("ab ab ab"), "ab ab ab")    # not two equal halves: left alone

    def test_both_layouts_parse_to_the_same_rows(self):
        marks = [[1, 1, 1, 0, 1], [1, 0, 1, 0, 0]]
        table, raw = task_baseline.parse_verifier(paste(marks)), task_baseline.parse_verifier(paste(marks, raw=True))
        self.assertEqual([[r["passed"] for r in run] for run in table], [[bool(m) for m in run] for run in marks])
        self.assertEqual([[r["passed"] for r in run] for run in raw], [[bool(m) for m in run] for run in marks])
        self.assertEqual(table[1][1]["why"], "why 2")
        self.assertEqual(task_baseline.parse_verifier("nothing that looks like a verifier screen\n"), [])

    def test_py9_paste_of_runs_back_to_back_with_no_marker(self):
        """task5 (2026-12-15): four runs pasted back to back, no 'Run #n' line, the first row at the top of the file,
        and the table header only before the fourth run. A repeated title starts the next run."""
        def block(marks):
            lines = []
            for n, ok in enumerate(marks, 1):
                lines += [f"The Agent does thing {n}.", "0123abcd-0000-4000-8000-00000000000" + str(n), f"1\t{'Pass' if ok else 'Fail'}\twhy {n}"]
            return "\n".join(lines)
        text = block([1, 0, 1]) + "\n" + block([1, 1, 1]) + "\n" + block([0, 0, 1]) + "\nRubric\tWeight\tDecision\tJustification\n" + block([1, 0, 0])
        parsed = task_baseline.parse_verifier(text)
        self.assertEqual([[r["passed"] for r in run] for run in parsed], [[True, False, True], [True, True, True], [False, False, True], [True, False, False]])
        self.assertEqual(task_baseline.parse_verifier("The Agent does thing 1.\nno tab here\n"), [])

    def test_py9_paste_with_only_table_headers_between_runs(self):
        """The PY-9 verifier screen pasted run by run: no 'Run #n' line, each run opens with the table header,
        and the 'Rubrics grading results' heading may sit above only some of them (task2, 2026-12-10)."""
        head = "Rubric\tWeight\tDecision\tJustification"
        def block(marks):
            lines = [head]
            for n, ok in enumerate(marks, 1):
                lines += [f"The Agent does thing {n}.", "0123abcd-0000-4000-8000-00000000000" + str(n), f"1\t{'Pass' if ok else 'Fail'}\twhy {n}"]
            return "\n".join(lines)
        text = block([1, 0]) + "\n" + block([0, 0]) + "\nRubrics grading results\n3/4\n\n" + block([1, 1]) + "\n"
        parsed = task_baseline.parse_verifier(text)
        self.assertEqual([[r["passed"] for r in run] for run in parsed], [[True, False], [False, False], [True, True]])
        self.assertEqual(parsed[1][0]["title"], "The Agent does thing 1.")

    def test_reward_cascade_and_bars(self):
        stats = task_baseline.statistics(rubric(), task_baseline.parse_verifier(paste([[1, 1, 1, 0, 1], [1, 1, 0, 0, 1], [0, 1, 1, 0, 0], [1, 1, 1, 1, 1]])))
        self.assertEqual(stats["unmatched"], [])
        self.assertEqual([round(r["reward"], 4) for r in stats["runs"]], [round(9 / 14, 4), round(4 / 14, 4), 0.0, 1.0])
        self.assertEqual(stats["runs"][2]["cascaded"], [2, 3])                        # the verifier passed them, but their parent failed
        self.assertEqual((stats["full_passes"], stats["pass_at_1"], stats["all_fail"]), (1, 0.25, []))
        self.assertAlmostEqual(stats["average"], (9 / 14 + 4 / 14 + 0 + 1) / 4)

    def test_rows_that_match_no_title_are_listed_not_guessed(self):
        other = rubric()
        other[3]["title"] = "The Agent's final response names the reviewer."
        stats = task_baseline.statistics(rubric(), task_baseline.parse_verifier(paste([[1, 1, 1, 1, 1]], rows=other)))
        self.assertEqual([(n, t[:30]) for n, t in stats["unmatched"]], [(1, "The Agent’s final response nam")])
        self.assertEqual((stats["runs"][0]["ungraded"], stats["runs"][0]["full_pass"]), ([4], False))


class Baseline(TempCase):
    def setUp(self):
        super().setUp()
        self.task, self.root, self.learn = made_up_task(self)
        (self.task / taskfiles.DECISION_MAP).write_text(RECORDS, encoding="utf-8")
        (self.task / rubric_check.RUBRIC).write_text(json.dumps(rubric(), indent=1), encoding="utf-8")
        for n, model in enumerate((FABLE, FABLE, ASTRA, ASTRA), 1):
            made_up_run(self.task / task_baseline.FOLDER / f"run{n}.json", model, [SEARCH, THREAD, MAIL, SEND], f"reply {n}")

    def run_it(self):
        return task_baseline.run("made_up_task", self.tasks, self.root, REFERENCES, self.learn)

    def checks(self, result, level=("warn", "block")):
        return [f["check"] for f in result["findings"] if f["level"] in level]

    def test_nothing_to_read_is_refused(self):
        for path in (self.task / task_baseline.FOLDER).glob("*.json"):
            path.unlink()
        with self.assertRaises(taskfiles.TaskProblem):
            self.run_it()
        self.assertFalse((self.task / "Working_Files/checks/baseline.json").exists())

    def test_without_the_verifier_paste_only_the_runs_are_read(self):
        result = self.run_it()
        self.assertNotIn("statistics", result)
        self.assertEqual(self.checks(result), [])
        self.assertIn("baseline.no_verifier", self.checks(result, ("info",)))
        self.assertEqual(len(result["runs"]), 4)

    def test_statistics_and_the_all_fail_sheet(self):
        (self.task / task_baseline.VERIFIER).write_text(paste([[1, 1, 1, 0, 1], [1, 1, 0, 0, 1], [0, 1, 1, 0, 0], [1, 1, 1, 0, 1]]), encoding="utf-8")
        result = self.run_it()
        stats = result["statistics"]
        self.assertEqual((round(stats["average"], 4), stats["pass_at_1"], stats["all_fail"]), (round(22 / 56, 4), 0.0, [4]))
        self.assertEqual(self.checks(result), ["baseline.all_fail_not_audited"])
        sheet = (self.task / task_baseline.SHEET).read_text(encoding="utf-8")
        self.assertIn("## Row 4 · weight 5", sheet)
        self.assertIn("- Run 3: why 3", sheet)
        analysis = (self.task / task_baseline.ANALYSIS).read_text(encoding="utf-8")
        self.assertIn("Average weighted reward **39.3%**", analysis)
        self.assertIn("| 3 | 0/5 | 0.0% | no | 2, 3 |", analysis)
        (self.task / task_baseline.AUDIT).write_text("# All-fail rubric audit\n\nRow 4: made-up entry for the test.\n", encoding="utf-8")
        self.assertEqual(self.checks(self.run_it()), [])

    def test_an_em_dash_in_the_all_fail_audit_breaks_the_owners_rule(self):
        (self.task / task_baseline.VERIFIER).write_text(paste([[1, 1, 1, 0, 1], [1, 1, 0, 0, 1], [0, 1, 1, 0, 0], [1, 1, 1, 0, 1]]), encoding="utf-8")
        (self.task / task_baseline.AUDIT).write_text("# All-fail rubric audit\n\nRow 4 \u2014 made-up entry for the test.\n", encoding="utf-8")
        result = self.run_it()
        self.assertEqual([(f["check"], f["level"], f["where"]) for f in result["findings"] if f["rule"] == "qc.no_em_dash"],
                         [("baseline.em_dash", "block", "11_AllFail_Audit.md line 3")])

    def test_too_easy_is_flagged_on_both_numbers(self):
        (self.task / task_baseline.VERIFIER).write_text(paste([[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 0, 1], [1, 1, 1, 1, 0]]), encoding="utf-8")
        result = self.run_it()
        self.assertEqual(self.checks(result), ["baseline.average", "baseline.pass_at_1"])
        self.assertIn("2 of 4 runs passed every row", next(f["message"] for f in result["findings"] if f["check"] == "baseline.pass_at_1"))

    def test_a_paste_of_another_rubric_or_of_too_few_runs(self):
        other = rubric()
        other[4]["title"] = "The Agent reads the #exec thread before sending the email."
        (self.task / task_baseline.VERIFIER).write_text(paste([[1, 1, 1, 0, 1]] * 3, rows=other), encoding="utf-8")
        got = self.checks(self.run_it())
        self.assertEqual(got.count("baseline.rows_unmatched"), 4)                     # one for the paste, one per run for the row left ungraded
        self.assertIn("baseline.run_count", got)

    def test_an_unreadable_paste_blocks_and_computes_nothing(self):
        (self.task / task_baseline.VERIFIER).write_text("the screen as a sentence, with no rows\n", encoding="utf-8")
        result = self.run_it()
        self.assertEqual(self.checks(result, ("block",)), ["baseline.verifier_unreadable"])
        self.assertNotIn("statistics", result)

    def test_run_findings_carry_over_with_the_baseline_counts(self):
        (self.task / task_baseline.FOLDER / "run4.json").unlink()
        result = self.run_it()
        self.assertEqual(self.checks(result), ["baseline.run_runs"])
        self.assertIn("2 Fable 5.2 and 2 GPT 6.2 Astra", result["findings"][0]["message"])

    def test_nothing_hand_written_is_touched(self):
        (self.task / task_baseline.VERIFIER).write_text(paste([[1, 1, 1, 0, 1]] * 4), encoding="utf-8")
        before = self.tree(self.task)
        self.run_it()
        after = self.tree(self.task)
        self.assertEqual({k for k in after if after[k] != before.get(k)},
                         {task_baseline.ANALYSIS, task_baseline.SHEET, "Working_Files/checks/baseline.json", "Working_Files/checks/history.jsonl"})


if __name__ == "__main__":
    unittest.main()
