"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for hyle-historia-commit-rhetor."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TextIO

from .engine import (
    analyze_hyle_source,
    audit_hyle_ast,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)
from .license_guard import check_license_status

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "hyle-historia-commit-rhetor-mcp"
SERVER_VERSION = "0.1.0"
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "lint_hyle_ast",
        "description": (
            "Audit Python file, directory, or source string for ceremonial "
            "boilerplate-to-essence (Hyle) AST ratio."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "target_path": {"type": "string"},
                "source": {"type": "string"},
                "max_ratio": {"type": "number"},
            },
        },
    },
    {
        "name": "synthesize_historia_changelog",
        "description": "Synthesize a causal architectural narrative changelog from unified diff.",
        "inputSchema": {
            "type": "object",
            "properties": {"diff_text": {"type": "string"}},
            "required": ["diff_text"],
        },
    },
    {
        "name": "lint_rhetor_triad",
        "description": "Lint commit/ADR text for Logos-Pathos-Ethos rationale triad completeness.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string"},
                "min_triad": {"type": "number"},
            },
            "required": ["text"],
        },
    },
    {
        "name": "solve_ci_gate_order",
        "description": (
            "Solve DAG-constrained fail-fast CI stage order minimizing expected cost "
            "and emit filter_ci_gate.sh."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "stages": {
                    "type": "array",
                    "items": {"type": "object"},
                }
            },
            "required": ["stages"],
        },
    },
    {
        "name": "check_license_status",
        "description": "Inspect OSS Apache-2.0 license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "lint_hyle_ast":
        max_ratio = float(arguments.get("max_ratio", 0.60))
        target_path = arguments.get("target_path")
        source = arguments.get("source")
        if isinstance(source, str):
            rep = analyze_hyle_source(source, max_ratio=max_ratio)
            return _tool_text_response(rep.to_dict(), is_error=rep.verdict == "FAIL")
        if isinstance(target_path, str):
            audit = audit_hyle_ast(Path(target_path), max_ratio=max_ratio)
            return _tool_text_response(audit.to_dict(), is_error=not audit.passed)
        return _tool_text_response(
            {"error": "Either 'target_path' or 'source' string is required"},
            is_error=True,
        )

    if name == "synthesize_historia_changelog":
        diff_text = arguments.get("diff_text")
        if not isinstance(diff_text, str):
            return _tool_text_response({"error": "'diff_text' string required"}, is_error=True)
        hist = synthesize_historia_changelog(diff_text)
        return _tool_text_response(hist.to_dict())

    if name == "lint_rhetor_triad":
        text = arguments.get("text")
        if not isinstance(text, str):
            return _tool_text_response({"error": "'text' string required"}, is_error=True)
        min_triad = float(arguments.get("min_triad", 0.60))
        rhetor = lint_rhetor_triad(text, min_triad=min_triad)
        return _tool_text_response(rhetor.to_dict(), is_error=not rhetor.passed)

    if name == "solve_ci_gate_order":
        stages = arguments.get("stages")
        if not isinstance(stages, list):
            return _tool_text_response({"error": "'stages' array required"}, is_error=True)
        try:
            plan = solve_ci_gate_order(stages)
            return _tool_text_response(plan.to_dict())
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "check_license_status":
        return _tool_text_response(check_license_status().to_dict())

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
