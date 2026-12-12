# 🧮 MCP Server Calculator

A mini project demonstrating how to build a **Model Context Protocol (MCP) Server** that exposes calculator operations as tools, allowing AI assistants and MCP-compatible clients to perform mathematical calculations.

## 🚀 Overview

The MCP Server Calculator is a lightweight project built to understand how MCP works and how external tools can be exposed to AI applications through a standardized protocol.

Instead of performing calculations directly, an AI assistant can interact with the calculator server, discover its available tools, and execute mathematical operations through MCP.

## ✨ Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division
- 🤖 AI assistant integration through MCP-compatible clients
- 🔌 Tool discovery and execution using the Model Context Protocol
- ⚡ Lightweight and easy to run locally

## 🛠️ Tech Stack

- **Language:** Python
- **Protocol:** Model Context Protocol (MCP)
- **Package Manager:** uv
- **Runtime:** Python

## 📁 Project Structure

```text
mcp-server-calculator/
│
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

*Note: Adjust the structure according to your actual project files.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd mcp-server-calculator
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Run the MCP server

```bash
uv run main.py
```

## 🔗 MCP Client Integration

You can connect this server to an MCP-compatible AI client.

Example configuration:

```json
{
  "mcpServers": {
    "calculator": {
      "command": "uv",
      "args": [
        "--directory",
        "PATH_TO_PROJECT",
        "run",
        "main.py"
      ]
    }
  }
}
```

Replace `PATH_TO_PROJECT` with the absolute path of your project directory.

## 🎯 Learning Objectives

Through this mini project, I explored:

- Understanding the Model Context Protocol (MCP).
- Creating an MCP server using Python.
- Exposing Python functions as MCP tools.
- Understanding tool discovery and tool execution.
- Connecting locally hosted MCP servers with AI clients.
- Exploring how AI assistants interact with external tools.

## 🔮 Future Improvements

- Add more advanced mathematical operations.
- Implement expression evaluation.
- Add input validation and error handling.
- Support additional MCP-compatible clients.

## Screenshot
<img width="1915" height="965" alt="Screenshot 2026-12-12 203950" src="https://github.com/user-attachments/assets/098aa804-b1f5-4bfb-bd1f-3bb2afcc2e6b" />
