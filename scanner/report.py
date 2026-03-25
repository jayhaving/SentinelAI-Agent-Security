def generate_json_report(findings: list):
    """
    Takes the raw findings and structures them.
    """
    total = len(findings)
    high_count = sum(1 for f in findings if f.get('severity') == 'HIGH')
    critical_count = sum(1 for f in findings if f.get('severity') == 'CRITICAL')
    
    report = {
        "summary": {
            "total_issues": total,
            "critical_issues": critical_count,
            "high_issues": high_count
        },
        "findings": findings
    }
    return report
