# 🛡️ AI Agent Vulnerability Scanner (SentinelAI)

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)

A cloud-ready static analysis tool built to secure AI Agents (like LangChain or AutoGen) by scanning for common vulnerabilities, misconfigurations, and dangerous tool usage. 

## 🚀 The Problem
As AI agents are given more autonomy and access to tools (like bash shells, database access, or Python REPLs), the risk of **prompt injection** resulting in remote code execution (RCE) or data exfiltration skyrockets. 

## 🛠️ The Solution
This project provides a rapid code-scanning API that identifies:
- 🚨 **Hardcoded Secrets:** OpenAI, Anthropic, or generic API keys baked into agent prompts or configuration.
- ⚠️ **Dangerous Tools:** Detection of unrestricted tools like `PythonREPLTool` or `ShellTool` instantiated in the codebase without proper sandboxing guardrails.

## 💻 Architecture
Built with cloud-native principles in mind:
- **Core Engine:** Python `ast` (Abstract Syntax Tree) and regex analyzers.
- **API Layer:** FastAPI for lightning-fast, async request handling.
- **Deployment:** Fully Dockerized, ready to be deployed to AWS App Runner, Azure Container Apps, or Google Cloud Run.

## 🏃‍♂️ Quickstart (Local)

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the FastAPI server:
   ```bash
   uvicorn api.main:app --reload
   ```
3. Send a POST request to analyze an agent script:
   ```bash
   curl -X 'POST' \
     'http://127.0.0.1:8000/scan' \
     -H 'Content-Type: application/json' \
     -d '{
     "code": "from langchain.tools import PythonREPLTool\nAPI_KEY = \"sk-ant-1234567890abcdef1234567890abcdef12345678\"\nrepl = PythonREPLTool()"
   }'
   ```

## 🔐 Security is a Shared Responsibility
This project is meant to act as a *guardrail* in the CI/CD pipeline of AI agent development. Catch the vulnerabilities before they hit production!
