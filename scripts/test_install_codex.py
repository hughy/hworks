import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class InstallTest(unittest.TestCase):
    def test_pi_upgrade_removes_only_retired_hworks_links(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory).resolve()
            root = home / "clone"
            for path in ("scripts/install.sh", "global/AGENTS.md", "extensions/tmpdir-default.ts"):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(Path(__file__).resolve().parents[1] / path, root / path)
            (root / "skills").mkdir()
            pi = home / ".pi/agent"
            roles = pi / "agents/hworks"
            extension = pi / "extensions/retired.ts"
            foreign = pi / "extensions/other.ts"
            for link, target in [(roles, root / "agents"), (extension, root / "extensions/retired.ts"),
                                 (foreign, home / "other.ts")]:
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(target)
            env = dict(os.environ, HOME=str(home), PI_CODING_AGENT_DIR=str(pi),
                       PI_SETTINGS=str(pi / "settings.json"), HWORKS_TASKS_DIR=str(home / "tasks"))
            install = ["bash", root / "scripts/install.sh"]
            check = subprocess.run([*install, "--check"], env=env, capture_output=True, text=True)
            self.assertIn("stale", check.stdout)
            self.assertTrue(roles.is_symlink())
            subprocess.run(install, env=env, check=True, capture_output=True)
            self.assertFalse(roles.is_symlink())
            self.assertFalse(extension.is_symlink())
            self.assertTrue(foreign.is_symlink())
            self.assertTrue((pi / "extensions/tmpdir-default.ts").is_file())

    def test_install_check_and_conflicts(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory).resolve()
            clone = home / "dev/hworks"
            shared = clone / "skills/example"
            shared.mkdir(parents=True)
            (shared / "SKILL.md").write_text("---\nname: example\ndescription: Example\n---\n")
            (shared / "reference.md").write_text("Reference")
            (clone / "global").mkdir()
            (clone / "global/AGENTS.md").write_text("Guidance")
            (clone / "scripts").mkdir()
            script = clone / "scripts/install.sh"
            shutil.copy2(Path(__file__).with_name("install.sh"), script)
            codex = home / "custom-codex"
            tasks = home / "tasks"
            env = dict(os.environ, HOME=str(home), CODEX_HOME=str(codex),
                       HWORKS_TASKS_DIR=str(tasks))

            def run(expected, *args):
                result = subprocess.run(
                    ["bash", script, "--codex", *args], cwd=home, env=env,
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                return result.stdout

            run(1, "--check")
            self.assertFalse((home / ".agents").exists())
            self.assertFalse(codex.exists())
            run(0)
            run(0)
            run(0, "--check")
            self.assertEqual((codex / "AGENTS.md").resolve(), clone / "global/AGENTS.md")
            self.assertTrue(tasks.is_dir())
            self.assertFalse((home / ".pi").exists())
            self.assertFalse((home / ".claude").exists())
            skill = home / ".agents/skills/example"
            self.assertEqual((skill / "SKILL.md").resolve(), shared / "SKILL.md")
            self.assertEqual((skill / "reference.md").read_text(), "Reference")

            removed = home / ".agents/skills/removed"
            removed.symlink_to(clone / "skills/removed")
            foreign = home / ".agents/skills/foreign"
            foreign.symlink_to(home / "elsewhere")
            self.assertIn("stale", run(1, "--check"))
            self.assertTrue(removed.is_symlink())
            run(0)
            self.assertFalse(removed.is_symlink())
            self.assertTrue(foreign.is_symlink())
            foreign.unlink()

            skill.unlink()
            skill.symlink_to(home / "other")
            self.assertIn("differs", run(1))
            self.assertEqual(skill.readlink(), home / "other")
