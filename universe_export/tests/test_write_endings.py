"""grab.py must write LF line endings on every operating system.

Manifest sha256 values are computed over these bytes, so a Windows assemble and a Unix assemble
have to produce the same files. Without open_w's newline='\\n', Python's text mode translates to
CRLF on Windows and every file's hash flips (seen for real on the S3 slice). Chunk md5s are
Postgres-computed over the rows joined by '\n' and are not these file bytes.
"""

import builtins
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import grab  # noqa: E402


class WriteEndings(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="grab-write-test-"))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, True))

    def test_open_w_asks_python_for_lf_on_every_platform(self):
        # the property that actually protects the fix: the newline='\n' argument reaches open().
        with mock.patch.object(grab, "open", create=True, wraps=builtins.open) as spy:
            with grab.open_w(self.tmp / "lines.txt") as handle:
                handle.write("first\nsecond\n")
            self.assertEqual(spy.call_args.kwargs.get("newline"), "\n")
        self.assertNotIn(b"\r", (self.tmp / "lines.txt").read_bytes())

    def test_no_write_text_is_left_anywhere(self):
        # Path.write_text honours newline= only on Python 3.10+, and omitting it was the defect.
        source = Path(grab.__file__).read_text(encoding="utf-8")
        self.assertNotIn(".write_text(", source)

    def test_write_json_writes_lf_without_a_trailing_newline(self):
        path = self.tmp / "nested" / "data.json"
        grab.write_json(path, {"a": [1, 2]})
        self.assertNotIn(b"\r", path.read_bytes())
        self.assertFalse(path.read_bytes().endswith(b"\n"))
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), {"a": [1, 2]})

    def test_the_manifest_is_reproducible_after_the_crlf_explanation(self):
        # the exact defect the S3 slice hit: the same content, written with CRLF, changes the hash.
        # open_w makes every system write the LF variant, which is what the rebuilt manifest holds.
        path = self.tmp / "row.jsonl"
        with grab.open_w(path) as handle:
            handle.write('{"t": "slack.slack_messages", "r": {"id": "abc"}}\n')
        lf = path.read_bytes()
        crlf = lf.replace(b"\n", b"\r\n")
        self.assertNotEqual(__import__("hashlib").sha256(lf).hexdigest(),
                            __import__("hashlib").sha256(crlf).hexdigest())
        self.assertNotIn(b"\r", lf)


if __name__ == "__main__":
    unittest.main()
