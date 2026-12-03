# SPDX-License-Identifier: GPL-3.0-only
"""Тесты `wait_ci.py`: аргументы, токен и разбор итога run без сети."""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wait_ci  # noqa: E402


class ParserTest(unittest.TestCase):
    def test_repo_and_run_are_required(self) -> None:
        with self.assertRaises(SystemExit):
            wait_ci.build_parser().parse_args([])
        with self.assertRaises(SystemExit):
            wait_ci.build_parser().parse_args(["123"])

    def test_defaults_and_values(self) -> None:
        args = wait_ci.build_parser().parse_args(
            ["--repo", "owner/name", "--interval", "5", "--timeout", "60", "123"])
        self.assertEqual(args.repo, "owner/name")
        self.assertEqual(args.run_id, 123)
        self.assertEqual(args.interval, 5.0)
        self.assertEqual(args.timeout, 60.0)
        self.assertIsNone(args.token)


class CredentialTest(unittest.TestCase):
    def test_explicit_token_wins(self) -> None:
        self.assertEqual(wait_ci.credential("explicit"), "explicit")

    def test_environment_token_is_used(self) -> None:
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": "env-token"}, clear=False):
            self.assertEqual(wait_ci.credential(), "env-token")

    def test_missing_token_is_empty(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True), \
             mock.patch.object(wait_ci.subprocess, "run", side_effect=OSError):
            self.assertEqual(wait_ci.credential(), "")


class SummaryTest(unittest.TestCase):
    def test_run_jobs_and_steps(self) -> None:
        run = {"id": 42, "status": "completed", "conclusion": "failure",
               "html_url": "https://github.com/o/r/actions/runs/42"}
        jobs = [{"name": "CI", "status": "completed", "conclusion": "failure",
                 "steps": [{"number": 1, "name": "Тесты", "status": "completed",
                            "conclusion": "failure"}]}]
        text = "\n".join(wait_ci.summary_lines(run, jobs))
        self.assertIn("run 42: completed/failure", text)
        self.assertIn("https://github.com/o/r/actions/runs/42", text)
        self.assertIn("CI: completed/failure", text)
        self.assertIn("1: Тесты -> completed/failure", text)


if __name__ == "__main__":
    unittest.main()
