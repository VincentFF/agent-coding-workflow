"""Exercise installation from a fixed local commit into disposable projects."""

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "distribution.json").read_bytes())


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class InstallTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.source = Path(tmp.name)
        for name in ("skills", "adapters", "templates", "scripts"):
            shutil.copytree(ROOT / name, cls.source / name,
                            ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
        shutil.copyfile(ROOT / "distribution.json", cls.source / "distribution.json")
        git = ["git", "-C", str(cls.source)]
        subprocess.run(git + ["init", "-q"], check=True)
        subprocess.run(git + ["add", "--", "skills", "templates", "scripts", "adapters",
                              "distribution.json"], check=True)
        subprocess.run(git + ["-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                              "-c", "commit.gpgSign=false", "commit", "-qm", "fixture"], check=True)
        cls.sha = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
        (cls.source / "skills/tdd/untracked").write_text("not for distribution")

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "existing project"
        self.project.mkdir()
        self.entry = self.project / "AGENTS.md"

    def install(self, *args, ok=True, sha=None):
        result = subprocess.run(
            [sys.executable, str(self.source / "scripts/install.py"), str(self.project),
             "--commit", sha or self.sha, *args], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0 if ok else 2, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def test_preview_install_and_repeat(self):
        self.entry.write_bytes(b"# Local rules\r\nDo not publish.")
        local = self.entry.read_bytes()
        opts = ["--adapter", "pi", "--adapter", "codex"]
        before = snapshot(self.project)
        self.install(*opts)
        self.assertEqual(snapshot(self.project), before)
        self.install(*opts, "--apply")
        self.assertTrue(self.entry.read_bytes().startswith(local))
        self.assertEqual(self.entry.read_text().count("agent-coding-workflow:begin"), 1)
        self.assertIn(".agents/skills/workflow-bootstrap/SKILL.md", self.entry.read_text())
        self.assertFalse((self.project / ".zcode").exists())
        self.assertTrue((self.project / ".pi/agents/code-reviewer.md").is_file())
        self.assertTrue((self.project / ".codex/agents/implementer.toml").is_file())
        self.assertFalse((self.project / ".agents/skills/tdd/untracked").exists())
        lock = json.loads((self.project / MANIFEST["lock"]["path"]).read_bytes())
        self.assertEqual(lock["commit"], self.sha)
        self.assertEqual(lock["version"], MANIFEST["version"])
        self.assertCountEqual(lock, MANIFEST["lock"]["fields"])
        block = (ROOT / "templates/agent-entry-block.md").read_bytes()
        self.assertEqual(lock["entryBlock"]["sha256"], hashlib.sha256(block).hexdigest())
        self.assertIn(block, self.entry.read_bytes())
        for name, digest in lock["files"].items():
            self.assertEqual(hashlib.sha256((self.project / name).read_bytes()).hexdigest(), digest)
        (self.project / ".agents/project-workflow.md").write_text("Project-owned decisions")
        self.entry.write_bytes(self.entry.read_bytes() + b"\nMore local rules\n")
        before = snapshot(self.project)
        self.install(*opts, "--apply")
        self.assertEqual(snapshot(self.project), before)

    def test_portable_tree_and_links(self):
        self.install("--apply")
        self.assertFalse((self.project / ".github").exists())
        self.assertEqual(list((self.project / ".agents").rglob("*.py")), [])
        root = (self.project / ".agents/skills").resolve()
        self.assertCountEqual(MANIFEST["skills"], [p.name for p in root.iterdir()])
        self.assertCountEqual(MANIFEST["skills"], [p.name for p in (ROOT / "skills").iterdir()
                                                   if p.is_dir()])
        for skill in MANIFEST["skills"]:
            self.assertIn(f"\nname: {skill}\n", (root / skill / "SKILL.md").read_text())
        for doc in root.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                if "://" in link:
                    continue
                path, _, anchor = link.partition("#")
                ref = (doc.parent / path).resolve() if path else doc
                self.assertTrue(ref.is_relative_to(root) and ref.is_file(), (doc, link))
                if anchor:
                    headings = re.findall(r"^#+ (.+)$", ref.read_text(), re.M)
                    self.assertIn(anchor, [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                           for h in headings], (doc, link))

    def test_conflicts_stop_before_writes(self):
        for name in (".agents/skills/tdd/local.md", ".zcode/agents/oracle.md",
                     ".agents/project-workflow.md", ".agents/workflow.lock.json",
                     "AGENTS.md"):
            with self.subTest(name=name), TemporaryDirectory() as target:
                self.project = Path(target)
                path = self.project / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("<!-- agent-coding-workflow:begin -->")
                before = snapshot(self.project)
                self.install("--adapter", "zcode", "--apply", ok=False)
                self.assertEqual(snapshot(self.project), before)

    def test_existing_skills_and_tracker_templates_are_preserved(self):
        for name in (".agents/skills/local/SKILL.md", ".github/pull_request_template.md"):
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("project content")
        before = snapshot(self.project)
        self.install("--apply")
        for name, data in before.items():
            self.assertEqual((self.project / name).read_bytes(), data)
        self.entry.write_bytes(self.entry.read_bytes() * 2)
        duplicate = snapshot(self.project)
        self.install("--apply", ok=False)
        self.assertEqual(duplicate, snapshot(self.project))

    def test_no_writes_through_symlinks(self):
        outside = self.project.parent / "outside"
        outside.mkdir()
        (self.project / ".agents").symlink_to(outside, target_is_directory=True)
        self.install("--apply", ok=False)
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse(self.entry.exists())

    def test_github_templates_are_opt_in_and_managed(self):
        self.install("--apply", "--github-templates")
        issue = self.project / ".github/ISSUE_TEMPLATE/delivery.md"
        pr = self.project / ".github/pull_request_template.md"
        self.assertIn("name: Delivery", issue.read_text())
        self.assertIn("## Acceptance", issue.read_text())
        self.assertIn("## Verification", pr.read_text())
        before = snapshot(self.project)
        self.install("--apply", "--github-templates")
        self.assertEqual(snapshot(self.project), before)
        pr.write_text("project-specific template")
        self.install("--apply", "--github-templates", ok=False)
        self.assertEqual(pr.read_text(), "project-specific template")

    def test_existing_pr_template_blocks_opt_in_before_writes(self):
        pr = self.project / ".github/pull_request_template.md"
        pr.parent.mkdir()
        pr.write_text("project-specific template")
        before = snapshot(self.project)
        result = self.install("--apply", "--github-templates", ok=False)
        self.assertIn("pull_request_template.md", result.stderr)
        self.assertEqual(snapshot(self.project), before)

    def test_unknown_adapter_does_not_install(self):
        self.install("--apply", "--adapter", "unknown", ok=False)
        self.assertEqual(snapshot(self.project), {})

    def test_pin_and_local_edits_are_respected(self):
        self.install("--apply", ok=False, sha="0" * 40)
        self.assertEqual(snapshot(self.project), {})
        self.install("--apply", "--adapter", "zcode")
        (self.project / ".zcode/agents/oracle.md").write_text("custom role")
        before = snapshot(self.project)
        self.install("--apply", "--adapter", "zcode", ok=False)
        self.assertEqual(snapshot(self.project), before)
