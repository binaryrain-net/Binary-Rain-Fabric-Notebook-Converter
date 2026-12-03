"""Regression tests for conversion path resolution."""

import unittest
from pathlib import Path

from converter.settings import resolve_path


class ResolvePathTests(unittest.TestCase):
    """Check that only relative paths use the configured working directory."""

    def test_absolute_path_bypasses_workdir(self) -> None:
        """Keep the drive, backslashes and spaces in an absolute source path."""
        source = Path.cwd() / "Fabric workspace" / "nb_x.Notebook"
        self.assertEqual(resolve_path(source, Path.cwd() / "other"), source)

    def test_relative_path_uses_workdir(self) -> None:
        """Resolve relative sources against the configured directory."""
        workdir = Path.cwd() / "local notebooks"
        source = Path("nb_x.Notebook")
        self.assertEqual(resolve_path(source, workdir), workdir / source)

    def test_home_path_bypasses_workdir(self) -> None:
        """Expand a home path before deciding whether it is absolute."""
        source = Path("~") / "nb_x.Notebook"
        self.assertEqual(resolve_path(source, Path.cwd() / "other"), Path.home() / "nb_x.Notebook")

    def test_relative_backslashes_are_normalized(self) -> None:
        """Keep support for relative Windows paths."""
        workdir = Path.cwd() / "local notebooks"
        self.assertEqual(
            resolve_path(Path(r"nested\nb_x.Notebook"), workdir),
            workdir / "nested" / "nb_x.Notebook",
        )
