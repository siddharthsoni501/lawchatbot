from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

from app.core_logic import perform_migration
from app.simulator import get_judge_response, get_migration_explanation, analyze_document

app = FastAPI(title="BNS Bridge API")

class MigrationRequest(BaseModel):
    act: str
    section: str
    api_key: str = ""

class SimulatorRequest(BaseModel):
    history: list
    api_key: str = ""

class DocumentRequest(BaseModel):
    document_text: str
    api_key: str = ""

@app.post("/api/migrate")
def migrate_section(req: MigrationRequest) -> Dict[str, Any]:
    result = perform_migration(req.act, req.section)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
        
    # If API key is provided, get the plain language and action steps
    if req.api_key:
        mapping_details = f"{req.act} {req.section} -> {result['new_act']} {result['new_section']}"
        llm_response = get_migration_explanation(req.api_key, mapping_details)
        result["llm_explanation"] = llm_response
        
        # Append LLM explanation to the verdict string
        result["verdict_text"] += f"\n{llm_response}"
        
    return result

@app.post("/api/simulate")
def simulate_courtroom(req: SimulatorRequest) -> Dict[str, Any]:
    response = get_judge_response(req.api_key, req.history)
    return {"response": response}

@app.post("/api/scan_document")
def scan_document(req: DocumentRequest) -> Dict[str, Any]:
    report = analyze_document(req.api_key, req.document_text)
    return {"report": report}
