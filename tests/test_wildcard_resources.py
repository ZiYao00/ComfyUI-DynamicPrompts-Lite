from __future__ import annotations

import importlib.util
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from uuid import uuid4

from dynamicprompts.wildcards import WildcardManager


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
RESOLVER_SOURCE = REPOSITORY_ROOT / "nodes" / "wildcard_refresh.py"


def load_resolver(plugin_root: Path):
    resolver_path = plugin_root / "nodes" / "wildcard_refresh.py"
    resolver_path.parent.mkdir(parents=True)
    shutil.copy2(RESOLVER_SOURCE, resolver_path)

    module_name = f"wildcard_refresh_test_{uuid4().hex}"
    spec = importlib.util.spec_from_file_location(module_name, resolver_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


class WildcardResourceTests(unittest.TestCase):
    def test_resolves_bundled_wildcards_for_renamed_installations(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            install_root = Path(temporary_directory)
            for index, plugin_name in enumerate((
                "ComfyUI-DynamicPrompts-Lite",
                "comfyui-dynamicprompts-lite",
                "test-plugin-name",
            )):
                with self.subTest(plugin_name=plugin_name):
                    plugin_root = install_root / f"installation-{index}" / plugin_name
                    colors = plugin_root / "wildcards" / "test" / "colors.txt"
                    colors.parent.mkdir(parents=True)
                    colors.write_text("green\nblue\n", encoding="utf-8")

                    resolver = load_resolver(plugin_root)
                    wildcards_folder = resolver.get_wildcards_folder()

                    self.assertEqual(wildcards_folder, plugin_root / "wildcards")
                    self.assertEqual(
                        list(
                            WildcardManager(path=wildcards_folder)
                            .get_values("__test/colors__")
                            .string_values
                        ),
                        ["blue", "green"],
                    )

    def test_missing_bundled_wildcards_reports_installation_details(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            plugin_root = Path(temporary_directory) / "renamed-plugin"
            resolver = load_resolver(plugin_root)
            expected_wildcards = plugin_root / "wildcards"

            with self.assertRaisesRegex(
                FileNotFoundError,
                "Bundled wildcard directory is unavailable",
            ) as error:
                resolver.get_wildcards_folder()

            message = str(error.exception)
            self.assertIn(str(plugin_root), message)
            self.assertIn(str(expected_wildcards), message)
            self.assertIn("Exists: False", message)
            self.assertFalse(expected_wildcards.exists())


if __name__ == "__main__":
    unittest.main()
