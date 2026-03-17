from pydantic import BaseModel
from typing import Optional, Dict, Any
import json
import os

from app.rules_engine import get_2026_rules_summary

# Load mappings
MAPPING_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "mappings")

def load_json(filename: str) -> Dict[str, Any]:
    with open(os.path.join(MAPPING_DIR, filename), "r") as f:
        return json.load(f)

ipc_map = load_json("ipc_to_bns.json")
crpc_map = load_json("crpc_to_bnss.json")
iea_map = load_json("iea_to_bsa.json")

def perform_migration(act: str, section: str) -> Dict[str, Any]:
    act_upper = act.upper()
    mapping = None
    if act_upper == "IPC":
        mapping = ipc_map
    elif act_upper == "CRPC":
        mapping = crpc_map
    elif act_upper == "IEA":
        mapping = iea_map
    else:
        return {"error": "Act not supported. Try IPC, CRPC, or IEA."}
        
    if section not in mapping:
        return {"error": f"Section {section} not found in {act_upper} mapping database."}
        
    data = mapping[section]
    
    # Apply rules engine to every query
    rules_advisory = get_2026_rules_summary()
    
    # Construct formatting
    verdict = f'''BNS BRIDGE: MIGRATION VERDICT
------------------------------
[MIGRATION STATUS]:     {act_upper} {section} → {data['new_act']} {data['new_section']}
[THE TRANSITION]:       {data['old_title']} vs. {data['new_title']}
[CHANGES]:              {data['changes']}
[SC PRECEDENT]:         {"Applies" if data['sc_precedent_applies'] else "Requires Review"}

[DIGITAL ADVISORY]:
{rules_advisory}
'''
    return {
        "success": True,
        "new_act": data['new_act'],
        "new_section": data['new_section'],
        "verdict_text": verdict
    }
