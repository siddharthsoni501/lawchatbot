# BNS Bridge — 2026 Hackathon Build

BNS Bridge is a Legal Migration Engine and Courtroom Training Simulator designed to help law students and professionals transition from the old Indian laws (IPC, CrPC, IEA) to the new 2026 framework (BNS, BNSS, BSA).

## Features
1. **Migration Engine:** Exact JSON mapping from old laws to new ones.
2. **2026 Digital-First Rules Engine:** Automatically flags the new digital rules (Zero FIR, e-summons, etc.) on every query.
3. **Courtroom Simulator:** A Gemini-powered AI persona acting as a stern Senior High Court Judge demanding the new code.
4. **Document Compliance Checker:** AI scanner to find "Zombie Laws" (outdated references) in legal documents.

## Project Structure
- `data/mappings/`: Deterministic JSON dicts for law routing.
- `app/main.py`: FastAPI backend entry point.
- `app/core_logic.py`, `app/rules_engine.py`: Engine rules and data processing.
- `app/simulator.py`: Gemini API integrations.
- `frontend/streamlit_app.py`: User Interface.

## How to Run

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the FastAPI Backend:**
   Open a terminal in the project root and run:
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Run the Streamlit Frontend:**
   Open a second terminal in the project root and run:
   ```bash
   streamlit run frontend/streamlit_app.py
   ```

4. **Using AI Features:**
   To use the Courtroom Simulator or the Document Scanner (or to get AI explanations on the Migration Engine), enter your Google Gemini API Key in the Streamlit UI sidebar.
