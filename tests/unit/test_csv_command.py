import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from table2xsv.bin import execute_from_command_line
from table2xsv.core.exceptions import CommandError
from table2xsv.core.helpers import call_command
from table2xsv.utils.getter import get_name
from paths import ASSETS_DIR


class TestCSVCommand(unittest.TestCase):
    """Test CSV Command"""

    command = "csv"

    def test_invalid_separator_preserves_existing_file(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "output.csv"
            target.write_text("original")
            for separator in ("", "::"):
                with self.subTest(separator=separator):
                    with self.assertRaisesRegex(CommandError, "separator"):
                        call_command(
                            "csv", str(ASSETS_DIR / "input.csv"),
                            separator=separator, outfile=str(target),
                        )
                    self.assertEqual(target.read_text(), "original")

    def test_csv_command(self):
        """Test CSV"""

        options = {"path": os.path.abspath(ASSETS_DIR / "input.csv")}
        argv = [get_name(), self.command, options["path"]]
        self.assertEqual(execute_from_command_line(argv), None)

    def test_help_by_command_name(self):
        """Test Help By Command Name"""

        with self.assertRaises(SystemExit):
            call_command(self.command, "--help", verbosity=0)

    def test_version_by_command_name(self):
        """Test Version By Command Name"""

        with self.assertRaises(SystemExit):
            call_command(self.command, "--version", verbosity=0)

    def test_unknown_args(self):
        """Test Unknown Command Error"""

        argv = [get_name(), self.command, "path", "-l", "82"]
        with self.assertRaises(SystemExit):
            execute_from_command_line(argv)
