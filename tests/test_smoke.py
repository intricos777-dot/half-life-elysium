#!/usr/bin/env python3
# Watermark: Living_Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
# Copyright (c) 2026 Living Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
# Licensed under Living Sin Proprietary License (LSPL-1.0)
# See LICENSE file for details.
"""Smoke test: game data + difficulties present.

The dream launcher (tools/hl1_dream.py) was removed 2026-10-01, so the
launcher-boot test that drove it went with it. The data assertions remain --
that data is still in the repo.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

def test_difficulties_present() -> None:
    diff = json.loads((REPO / "Content" / "Data" / "Difficulties.json").read_text())
    assert "casual" in diff["profiles"] and "legend" in diff["profiles"]
    assert diff["profiles"]["casual"]["player"]["health"] == 150
    assert diff["profiles"]["legend"]["player"]["health"] == 100

if __name__ == "__main__":
    test_difficulties_present()
    print("half-life-elysium smoke tests pass")
