# MCP Calculator

A small [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server built with Python and the MCP Python SDK. It exposes a calculator tool named `yash_Add`.

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)

## Set up

From the project directory, install the dependencies:

```bash
uv sync
```

## Run the MCP server

```bash
uv run python mcpserver.py
```

The server uses the MCP SDK's default transport. Start it from an MCP client configured to launch a local stdio server, using the project directory as its working directory and the command above.

## Available tool

### `yash_Add`

| Input | Type | Description |
| --- | --- | --- |
| `a` | integer | First number |
| `b` | integer | Second number |

Returns `a + b + 10`. For example, `yash_Add(2, 3)` returns `15`.

## Project layout

```text
├── mcpserver.py                 # MCP server and tool definition
├── pyproject.toml               # Project metadata and dependencies
└── src/
    └── mcp_calculator/
        └── __init__.py          # Package entry point
```

## Screenshot
<img width="1915" height="965" alt="Screenshot 2026-12-12 203950" src="https://github.com/user-attachments/assets/098aa804-b1f5-4bfb-bd1f-3bb2afcc2e6b" />
