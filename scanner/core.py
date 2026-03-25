from .rules import scan_text_for_secrets, scan_ast_for_dangerous_tools

def analyze_code(code_snippet: str):
    """
    Main orchestration function to run all rules against a snippet of code.
    """
    secret_findings = scan_text_for_secrets(code_snippet)
    tool_findings = scan_ast_for_dangerous_tools(code_snippet)
    
    all_findings = secret_findings + tool_findings
    
    # Sort by line number
    all_findings.sort(key=lambda x: x.get('line', 0))
    
    return all_findings
