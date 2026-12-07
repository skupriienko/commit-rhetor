"""Integration tests for CLI commands and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import json
from pathlib import Path

from hyle_historia_commit_rhetor.cli import main as cli_main
from hyle_historia_commit_rhetor.mcp_server import (
    MAX_PAYLOAD_BYTES,
    MCP_PROTOCOL_VERSION,
    handle_raw_line,
)


def test_cli_hyle_and_ci_gate(tmp_path: Path, capsys: object) -> None:
    py_file = tmp_path / "sample.py"
    py_file.write_text(
        "def add(a: int, b: int) -> int:\n    return a + b\n",
        encoding="utf-8",
    )
    assert cli_main(["hyle", str(py_file), "--format", "json"]) == 0

    stages_file = tmp_path / "stages.json"
    stages_file.write_text(
        json.dumps(
            [
                {
                    "name": "lint",
                    "command": "ruff check .",
                    "cost_seconds": 2.0,
                    "fail_probability": 0.5,
                },
                {
                    "name": "unit",
                    "command": "pytest",
                    "cost_seconds": 20.0,
                    "fail_probability": 0.1,
                },
            ]
        ),
        encoding="utf-8",
    )
    assert cli_main(["ci-gate", str(stages_file), "--emit-script"]) == 0


def test_cli_historia_and_rhetor(tmp_path: Path) -> None:
    diff_file = tmp_path / "changes.diff"
    diff_file.write_text(
        "diff --git a/src/engine.py b/src/engine.py\n"
        "+++ b/src/engine.py\n+def f():\n+    return 1\n",
        encoding="utf-8",
    )
    assert cli_main(["historia", str(diff_file), "--format", "markdown"]) == 0

    msg_file = tmp_path / "msg.txt"
    msg_file.write_text("wip", encoding="utf-8")
    assert cli_main(["rhetor", str(msg_file), "--format", "text"]) == 1


def test_mcp_initialize_and_tools_list() -> None:
    init_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    )
    assert init_resp is not None
    assert init_resp["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION

    list_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    )
    assert list_resp is not None
    tools = list_resp["result"]["tools"]
    assert len(tools) >= 4
    tool_names = {t["name"] for t in tools}
    assert {
        "lint_hyle_ast",
        "synthesize_historia_changelog",
        "lint_rhetor_triad",
        "solve_ci_gate_order",
        "check_license_status",
    }.issubset(tool_names)


def test_mcp_tools_call_and_4mib_guard() -> None:
    call_resp = handle_raw_line(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "solve_ci_gate_order",
                    "arguments": {
                        "stages": [
                            {
                                "name": "ruff",
                                "command": "ruff check .",
                                "cost_seconds": 1.0,
                                "fail_probability": 0.4,
                            }
                        ]
                    },
                },
            }
        )
    )
    assert call_resp is not None
    assert call_resp["result"]["isError"] is False
    payload = json.loads(call_resp["result"]["content"][0]["text"])
    assert payload["ordered_stages"][0]["name"] == "ruff"

    oversized = "x" * (MAX_PAYLOAD_BYTES + 128)
    err_resp = handle_raw_line(oversized)
    assert err_resp is not None
    assert err_resp["error"]["code"] == -32600
