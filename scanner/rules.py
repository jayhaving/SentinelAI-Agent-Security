import re
import ast

# Regex patterns for common secrets
SECRET_PATTERNS = {
    "OpenAI API Key": re.compile(r"sk-[a-zA-Z0-9]{48}"),
    "Anthropic API Key": re.compile(r"sk-ant-[a-zA-Z0-9_-]{40,}"),
    "Generic Secret": re.compile(r"(api_key|password|secret)[\s]*=[\s]*['\"][a-zA-Z0-9_\-]+['\"]", re.IGNORECASE)
}

# Dangerous tool classes in LangChain/AutoGen
DANGEROUS_TOOLS = [
    "PythonREPLTool",
    "ShellTool",
    "requests_get",
    "requests_post"
]

def scan_text_for_secrets(text: str):
    findings = []
    lines = text.split('\n')
    for i, line in enumerate(lines):
        for name, pattern in SECRET_PATTERNS.items():
            if pattern.search(line):
                findings.append({
                    "type": "Hardcoded Secret",
                    "severity": "HIGH",
                    "description": f"Found {name} on line {i+1}",
                    "line": i+1
                })
    return findings

def scan_ast_for_dangerous_tools(text: str):
    findings = []
    try:
        tree = ast.parse(text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in DANGEROUS_TOOLS:
                        findings.append({
                            "type": "Dangerous Tool Setup",
                            "severity": "CRITICAL",
                            "description": f"Instantiation of dangerous tool: {node.func.id} at line {node.lineno}",
                            "line": node.lineno
                        })
    except SyntaxError:
        # If it's not valid Python, we can't AST parse it
        pass
    return findings
