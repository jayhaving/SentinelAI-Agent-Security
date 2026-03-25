from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from scanner.core import analyze_code
from scanner.report import generate_json_report

app = FastAPI(
    title="AI Agent Vulnerability Scanner",
    description="A Cloud-ready API for static analysis of AI Agent code.",
    version="1.0.0"
)

class ScanRequest(BaseModel):
    code: str

class ScanResponse(BaseModel):
    summary: dict
    findings: list

@app.post("/scan", response_model=ScanResponse)
async def scan_agent_code(request: ScanRequest):
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code snippet cannot be empty")
        
    findings = analyze_code(request.code)
    report = generate_json_report(findings)
    return report

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
