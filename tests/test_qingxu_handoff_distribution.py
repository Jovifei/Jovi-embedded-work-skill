"""Verify the shipped plugin, using synthetic directories and no Codex account."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/qingxu-handoff"
VERSION = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))["version"]
RELEASE = ROOT / f"docs/qingxu-handoff/versions/{VERSION}.json"


class QingxuDistributionTests(unittest.TestCase):
    def test_version_archive_and_all_payload_bytes(self):
        release = json.loads(RELEASE.read_text(encoding="utf-8"))
        manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], release["version"])
        archive_path = ROOT / release["package"]["path"]
        self.assertEqual(archive_path.stat().st_size, release["package"]["bytes"])
        self.assertEqual(hashlib.sha256(archive_path.read_bytes()).hexdigest(), release["package"]["sha256"])
        for name, expected in release["payload_sha256"].items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), expected, name)
        with zipfile.ZipFile(archive_path) as archive:
            self.assertEqual(len(archive.namelist()), 11)
            for name in archive.namelist():
                source = {"README.md": "plugins/qingxu-handoff/README.md",
                          "LICENSE": "plugins/qingxu-handoff/LICENSE"}.get(name, name)
                self.assertIn(source, release["payload_sha256"])
                self.assertEqual(archive.read(name), (ROOT / source).read_bytes(), name)
        marketplace = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual((ROOT / marketplace["plugins"][0]["source"]["path"]).resolve(), PLUGIN.resolve())

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="qingxu-distribution-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.parent = self.root / "项目 父目录"
        self.worktree = self.parent / "worktrees" / "中文 '工作树'"
        self.worktree.mkdir(parents=True)
        self.store = self.root / "isolated-store"
        self.input = self.root / "input.md"
        self.input.write_text("下一步核对功能；这是合成资料。\n", encoding="utf-8")

    def cli(self, *args):
        result = subprocess.run([sys.executable, "-B", str(PLUGIN / "scripts/handoff.py"), *args,
                                 "--store", str(self.store)], cwd=self.parent,
                                capture_output=True, text=True, encoding="utf-8", timeout=20)
        return result.returncode, json.loads(result.stdout)

    def save(self):
        code, saved = self.cli("save", "--project", str(self.worktree), "--input", str(self.input),
                               "--source", "distribution-check")
        self.assertEqual(code, 0, saved)
        self.assertEqual(saved["status"], "SAVED_READ_VERIFIED")
        return saved

    def test_parent_cwd_resumes_exact_worktree_from_complete_prompt(self):
        saved = self.save()
        copied = saved["resume_prompt"].replace("\\\\", "\\\\\\").replace("\n", "\\\n")
        paths = [json.JSONDecoder().raw_decode(line.split("：", 1)[1])[0] for line in copied.splitlines()
                 if "（JSON字符串）：" in line]
        self.assertEqual([Path(p) for p in paths], [self.worktree.resolve(), Path(saved["file"])])
        self.assertEqual(paths[0], self.worktree.resolve().as_posix())
        file = Path(paths[1])
        before, mtime = file.read_bytes(), file.stat().st_mtime_ns
        code, loaded = self.cli("read", "--project", paths[0], "--file", paths[1])
        self.assertEqual(code, 0, loaded)
        self.assertEqual(loaded["status"], "READ_VERIFIED")
        self.assertEqual(loaded["summary"], self.input.read_text(encoding="utf-8"))
        self.assertEqual(file.read_bytes(), before)
        self.assertEqual(file.stat().st_mtime_ns, mtime)
        code, rejected = self.cli("read", "--project", str(self.parent), "--file", paths[1])
        self.assertEqual(code, 1)
        self.assertEqual(rejected["status"], "ERROR")

    def test_modified_summary_is_rejected(self):
        saved = self.save()
        with Path(saved["file"]).open("a", encoding="utf-8") as file:
            file.write("tampered\n")
        code, rejected = self.cli("read", "--project", str(self.worktree), "--file", saved["file"])
        self.assertEqual(code, 1)
        self.assertEqual(rejected["status"], "ERROR")


if __name__ == "__main__":
    unittest.main()
