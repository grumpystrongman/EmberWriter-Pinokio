"""Exercise SQLite WAL snapshots and non-destructive migration with synthetic data."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import manage


class DeploymentTests(unittest.TestCase):
    def test_missing_ollama_on_linux_mac_and_windows_arm_does_not_block_install(self):
        for system, machine in (("linux", "x86_64"), ("linux", "aarch64"),
                                ("darwin", "arm64"), ("win32", "ARM64")):
            with self.subTest(system=system, machine=machine), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                app = root / "app"
                app.mkdir()
                with patch.object(manage, "ROOT", root), patch.object(manage, "APP", app), \
                     patch.object(manage.sys, "platform", system), \
                     patch.object(manage.platform, "machine", return_value=machine), \
                     patch.object(manage.shutil, "which", return_value=None), \
                     patch.object(Path, "is_file", return_value=False), \
                     patch.object(manage.urllib.request, "urlretrieve") as download, \
                     patch.object(manage.subprocess, "run") as command, \
                     patch.object(manage.sys, "argv", ["manage.py", "install"]):
                    manage.main()
                    download.assert_not_called()
                    command.assert_not_called()
                self.assertTrue((root / ".installed").is_file())
                self.assertTrue((root / "data" / "projects").is_dir())

    def test_existing_native_ollama_is_reused_without_downloading(self):
        with tempfile.TemporaryDirectory() as folder:
            executable = str(Path(folder) / "ollama")
            with patch.object(manage.shutil, "which", return_value=executable), \
                 patch.dict(os.environ, {"PATH": "original"}), \
                 patch.object(manage.urllib.request, "urlretrieve") as download:
                self.assertEqual(manage.ollama_executable(install=True), executable)
                self.assertEqual(os.environ["PATH"].split(os.pathsep)[0], folder)
                download.assert_not_called()

    def test_optional_runtime_failure_does_not_erase_author_data(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            app = root / "app"
            app.mkdir()
            (root / "data").mkdir()
            draft = root / "data" / "draft.md"
            draft.write_text("my draft", encoding="utf-8")
            for failure in (OSError("download unavailable"), subprocess.CalledProcessError(1, "ollama")):
                with self.subTest(failure=failure), patch.object(manage, "ROOT", root), \
                     patch.object(manage, "APP", app), \
                     patch.object(manage, "ollama_executable", side_effect=failure), \
                     patch.object(manage.sys, "argv", ["manage.py", "install"]):
                    manage.main()
                    self.assertTrue((root / ".installed").is_file())
                    self.assertEqual(draft.read_text(encoding="utf-8"), "my draft")

    def test_explicit_model_install_without_cli_exits_with_native_guidance(self):
        with patch.object(manage.sys, "platform", "linux"), \
             patch.object(manage, "ollama_executable", return_value=""), \
             patch.object(manage.subprocess, "run") as command:
            with self.assertRaisesRegex(SystemExit, "https://docs.ollama.com/linux"):
                manage.models()
            command.assert_not_called()

    def test_windows_x64_keeps_standalone_provisioning(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            def download(_url, archive):
                import zipfile
                with zipfile.ZipFile(archive, "w") as bundle:
                    bundle.writestr("ollama.exe", "synthetic placeholder")
            with patch.object(manage, "ROOT", root), \
                 patch.object(manage.sys, "platform", "win32"), \
                 patch.object(manage.platform, "machine", return_value="AMD64"), \
                 patch.dict(os.environ, {"PATH": "", "LOCALAPPDATA": ""}), \
                 patch.object(manage.shutil, "which", return_value=None), \
                 patch.object(manage.urllib.request, "urlretrieve", side_effect=download) as provision:
                executable = manage.ollama_executable(install=True)
                self.assertEqual(Path(executable), root / "runtime" / "ollama" / "ollama.exe")
                self.assertTrue(Path(executable).is_file())
                provision.assert_called_once()

    def test_wal_snapshot_verifies_and_releases_windows_handles(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "source"
            source.mkdir()
            (source / "chapter.md").write_text("Synthetic manuscript", encoding="utf-8")
            con = sqlite3.connect(source / "story.db")
            try:
                con.execute("PRAGMA journal_mode=WAL")
                con.execute("CREATE TABLE revisions (body TEXT)")
                con.execute("INSERT INTO revisions VALUES ('persisted revision')")
                con.commit()
                dest = root / "staging"
                self.assertEqual(manage.copy_verified(source, dest), 2)
                dest.rename(root / "data")  # fails on Windows if backup leaves handles open
                copy = sqlite3.connect(root / "data" / "story.db")
                try:
                    self.assertEqual(copy.execute("SELECT body FROM revisions").fetchone()[0], "persisted revision")
                finally:
                    copy.close()
                self.assertFalse((root / "data" / "story.db-wal").exists())
            finally:
                con.close()

    def test_reinstall_does_not_overwrite_existing_data_or_preferences(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "source"
            (source / "data").mkdir(parents=True)
            (source / "data" / "chapter.md").write_text("old", encoding="utf-8")
            (source / ".ember").mkdir()
            (source / ".ember" / "local-models.json").write_text('{"preferred_model":"old"}')
            launcher = root / "launcher"
            app = launcher / "app"
            app.mkdir(parents=True)
            (launcher / "config.local.json").write_text(json.dumps({"source": str(source)}))
            with patch.object(manage, "ROOT", launcher), patch.object(manage, "APP", app):
                manage.seed_data()
                (launcher / "data" / "chapter.md").write_text("new", encoding="utf-8")
                preference = app / ".ember" / "local-models.json"
                preference.write_text('{"preferred_model":"new"}')
                manage.seed_data()
                self.assertEqual((launcher / "data" / "chapter.md").read_text(), "new")
                self.assertIn('"new"', preference.read_text())
                self.assertEqual((source / "data" / "chapter.md").read_text(), "old")


if __name__ == "__main__":
    unittest.main()
