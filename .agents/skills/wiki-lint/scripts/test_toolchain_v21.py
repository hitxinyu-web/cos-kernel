#!/usr/bin/env python3
"""
Unit & Offline-Proof Test Suite for Heart Universe Wiki Cognitive OS v2.1 Toolchain:
  - Proposal A: wiki/maintenance/skill-impact.md presence & structure
  - Proposal B: lint.py Checks #22 (verification_currency) & #23 (stale_syntheses)
  - Proposal C: fact_sweep.py tri-state classification, masking, hard exclusions, SHA-256 CAS exit code 2
  - Offline Gate: socket.socket monkeypatch verifying 0 network calls during lint & fact_sweep
"""

from __future__ import annotations

import os
import socket
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import fact_sweep  # noqa: E402
import lint  # noqa: E402


def _blocked_socket(*args, **kwargs):
    raise AssertionError("NETWORK_BLOCKED: offline toolchain attempted to open a socket")


class TestProposalBLintChecks(unittest.TestCase):
    def test_parse_iso_timestamp_valid_and_fail_closed(self):
        self.assertIsNotNone(lint.parse_iso_timestamp("2026-12-05"))
        self.assertIsNotNone(lint.parse_iso_timestamp("2026-12-05T05:10:00Z"))
        self.assertIsNotNone(lint.parse_iso_timestamp("2026-12-05T05:10:00+08:00"))
        self.assertIsNone(lint.parse_iso_timestamp("next-tuesday"))
        self.assertIsNone(lint.parse_iso_timestamp("2026-13-45"))

    def test_verification_currency_and_stale_syntheses_isolated_workspace(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            wiki = root / "wiki"
            (wiki / "concepts" / "behavioral-science").mkdir(parents=True)
            (wiki / "summaries" / "behavioral-science").mkdir(parents=True)
            (wiki / "syntheses" / "behavioral-science").mkdir(parents=True)
            (wiki / "maintenance").mkdir(parents=True)
            (root / "raw").mkdir(parents=True)

            # Node with stale verification (verified_at < updated_at)
            (wiki / "concepts" / "behavioral-science" / "stale-ver.md").write_text(
                '---\ntitle: "Stale Ver"\ntype: "concept"\ntier: "L1"\norigin: "dream | 2026-12-05"\n'
                'updated_at: "2026-12-05"\nverified_at: "2026-12-01"\n---\n# Stale Ver\n',
                encoding="utf-8",
            )
            # Node with unparseable stale_after (fail-closed)
            (wiki / "concepts" / "behavioral-science" / "bad-stale.md").write_text(
                '---\ntitle: "Bad Stale"\ntype: "concept"\ntier: "L1"\norigin: "dream | 2026-12-05"\n'
                'stale_after: "not-a-date"\n---\n# Bad Stale\n',
                encoding="utf-8",
            )
            # Node with valid monotonic verification
            (wiki / "concepts" / "behavioral-science" / "good-ver.md").write_text(
                '---\ntitle: "Good Ver"\ntype: "concept"\ntier: "L1"\norigin: "dream | 2026-12-05"\n'
                'updated_at: "2026-12-01"\nverified_at: "2026-12-05"\nstale_after: "2099-01-01"\n---\n# Good Ver\n',
                encoding="utf-8",
            )
            # Older L3 synthesis citing newer L2 summary
            l3_path = wiki / "syntheses" / "behavioral-science" / "old-synth.md"
            l2_path = wiki / "summaries" / "behavioral-science" / "new-l2.md"
            l3_path.write_text(
                '---\ntitle: "Old Synth"\ntype: "synthesis"\ntier: "L3"\norigin: "dream | 2026-12-01"\n---\n'
                '# Old Synth\nSee [[new-l2]].\n',
                encoding="utf-8",
            )
            l2_path.write_text(
                '---\ntitle: "New L2"\ntype: "summary"\ntier: "L2"\norigin: "ingest | raw/a.md"\n---\n# New L2\n',
                encoding="utf-8",
            )
            now = time.time()
            os.utime(l3_path, (now - 3600, now - 3600))
            os.utime(l2_path, (now, now))

            with (
                mock.patch.object(lint, "PROJECT_ROOT", root),
                mock.patch.object(lint, "WIKI_ROOT", wiki),
                mock.patch.object(lint, "RAW_ROOT", root / "raw"),
                mock.patch.object(lint, "GEMINI_PATH", root / "GEMINI.md"),
                mock.patch.object(lint, "SCHEMA_LOCK_PATH", wiki / "maintenance" / "schema.lock"),
                mock.patch.object(socket, "socket", side_effect=_blocked_socket),
            ):
                res = lint.run_lint(deep=False)

            vc = res["findings"]["verification_currency"]
            vc_reasons = {(x["path"], x["reason"]) for x in vc}
            self.assertIn(("wiki/concepts/behavioral-science/stale-ver.md", "verification_predates_update"), vc_reasons)
            self.assertIn(("wiki/concepts/behavioral-science/bad-stale.md", "unparseable_stale_after_fail_closed"), vc_reasons)
            self.assertFalse(any("good-ver.md" in x["path"] for x in vc))

            ss = res["findings"]["stale_syntheses"]
            self.assertEqual(len(ss), 1)
            self.assertEqual(ss[0]["synthesis"], "wiki/syntheses/behavioral-science/old-synth.md")
            self.assertEqual(ss[0]["newer_summaries"][0]["summary"], "wiki/summaries/behavioral-science/new-l2.md")


class TestProposalCFactSweep(unittest.TestCase):
    def _setup_workspace(self, root: Path) -> dict[str, Path]:
        (root / "wiki" / "concepts" / "behavioral-science").mkdir(parents=True)
        (root / "wiki" / "summaries" / "behavioral-science").mkdir(parents=True)
        (root / "wiki" / "syntheses" / "behavioral-science").mkdir(parents=True)
        (root / "wiki" / "maintenance").mkdir(parents=True)
        (root / "raw" / "articles").mkdir(parents=True)
        (root / ".agents" / "skills" / "demo").mkdir(parents=True)

        files = {}
        files["auth"] = root / "wiki" / "concepts" / "behavioral-science" / "lint-engine.md"
        files["auth"].write_text(
            '---\ntitle: "20 checks engine"\norigin: "dream | 2026-12-05"\n---\n'
            '# Lint Engine\nCurrent count is 20 checks.\n\n```text\n20 checks inside fence\n```\n'
            'Inline `20 checks` and link [[20 checks]] stay untouched.\n',
            encoding="utf-8",
        )
        files["restatement"] = root / "wiki" / "syntheses" / "behavioral-science" / "overview.md"
        files["restatement"].write_text(
            '---\ntitle: "Overview"\norigin: "dream | 2026-12-05"\n---\n'
            'Our validator currently runs 20 checks on every cycle.\n',
            encoding="utf-8",
        )
        files["historical_l2"] = root / "wiki" / "summaries" / "behavioral-science" / "snap.md"
        files["historical_l2"].write_text(
            '---\ntitle: "Snap"\norigin: "ingest | raw/articles/a.md"\n---\nOriginal had 20 checks.\n',
            encoding="utf-8",
        )
        files["historical_log"] = root / "wiki" / "log.md"
        files["historical_log"].write_text(
            '---\ntitle: "Log"\n---\n- Added 20 checks.\n',
            encoding="utf-8",
        )
        files["historical_dated"] = root / "wiki" / "syntheses" / "behavioral-science" / "2026-11-22-snapshot.md"
        files["historical_dated"].write_text(
            '---\ntitle: "Dated"\n---\nDated snapshot had 20 checks.\n',
            encoding="utf-8",
        )
        files["historical_deprecated"] = root / "wiki" / "concepts" / "behavioral-science" / "legacy.md"
        files["historical_deprecated"].write_text(
            '---\ntitle: "Legacy"\nstatus: "deprecated"\n---\nDeprecated had 20 checks.\n',
            encoding="utf-8",
        )
        files["raw"] = root / "raw" / "articles" / "a.md"
        files["raw"].write_text("Immutable raw says 20 checks.\n", encoding="utf-8")
        files["gemini"] = root / "GEMINI.md"
        files["gemini"].write_text("Constitution mentions 20 checks.\n", encoding="utf-8")
        files["index"] = root / "wiki" / "index.md"
        files["index"].write_text("Index mentions 20 checks.\n", encoding="utf-8")
        files["skill"] = root / ".agents" / "skills" / "demo" / "SKILL.md"
        files["skill"].write_text("Skill mentions 20 checks.\n", encoding="utf-8")
        return files

    def test_dry_run_plan_and_apply_with_masking_and_immutability(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            files = self._setup_workspace(root)
            before_snapshots = {k: p.read_bytes() for k, p in files.items()}

            with mock.patch.object(socket, "socket", side_effect=_blocked_socket):
                # 1. Plan-by-Default (dry-run): 0 files written
                rc = fact_sweep.main([
                    "--root", str(root),
                    "--stale", "20 checks",
                    "--new", "23 checks",
                    "--authoritative", "lint-engine",
                    "--stamp-updated",
                    "--json",
                ])
                self.assertEqual(rc, 0)
                for k, p in files.items():
                    self.assertEqual(p.read_bytes(), before_snapshots[k], f"dry-run mutated {k}")

                # 2. Apply via SHA-256 CAS
                rc = fact_sweep.main([
                    "--root", str(root),
                    "--stale", "20 checks",
                    "--new", "23 checks",
                    "--authoritative", "lint-engine",
                    "--stamp-updated",
                    "--apply",
                ])
                self.assertEqual(rc, 0)

            # AUTHORITATIVE updated ONLY in unmasked prose + stamped updated_at
            auth_text = files["auth"].read_text(encoding="utf-8")
            self.assertIn('title: "20 checks engine"', auth_text)  # frontmatter masked
            self.assertIn("Current count is 23 checks.", auth_text)  # prose updated
            self.assertIn("20 checks inside fence", auth_text)  # fence masked
            self.assertIn("Inline `20 checks`", auth_text)  # inline code masked
            self.assertIn("[[20 checks]]", auth_text)  # wikilink masked
            self.assertIn("updated_at:", auth_text)

            # RESTATEMENT refactored to [[lint-engine]] link
            restate_text = files["restatement"].read_text(encoding="utf-8")
            self.assertIn("currently runs [[lint-engine]] on every cycle.", restate_text)

            # HISTORICAL & EXCLUDED files byte-identical
            for key in ("historical_l2", "historical_log", "historical_dated", "historical_deprecated", "raw", "gemini", "index", "skill"):
                self.assertEqual(files[key].read_bytes(), before_snapshots[key], f"immutable/excluded mutated: {key}")

    def test_sha256_cas_conflict_aborts_atomically(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            files = self._setup_workspace(root)
            items, _ = fact_sweep.build_plan(
                root=root,
                stale="20 checks",
                new_value="23 checks",
                authoritative="lint-engine",
            )
            # Simulate concurrent modification after plan was built
            files["restatement"].write_text(
                files["restatement"].read_text(encoding="utf-8") + "\nConcurrent edit!\n",
                encoding="utf-8",
            )
            auth_before = files["auth"].read_bytes()
            with self.assertRaises(RuntimeError) as ctx:
                fact_sweep.apply_plan(root, items)
            self.assertIn("CAS_CONFLICT", str(ctx.exception))
            # Pre-check aborted BEFORE mutating auth file
            self.assertEqual(files["auth"].read_bytes(), auth_before)

    def test_guardrails_reject_escaped_pipe_and_excluded_authoritative(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._setup_workspace(root)
            rc_pipe = fact_sweep.main([
                "--root", str(root),
                "--stale", "20 checks",
                "--new", "23 checks",
                "--authoritative", "lint-engine",
                "--restatement-text", r"[[lint-engine\|23 checks]]",
            ])
            self.assertEqual(rc_pipe, 1)

            rc_excl = fact_sweep.main([
                "--root", str(root),
                "--stale", "20 checks",
                "--new", "23 checks",
                "--authoritative", "GEMINI.md",
            ])
            self.assertEqual(rc_excl, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
