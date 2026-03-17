import streamlit as st
import requests
import os

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="BNS Bridge 2026", layout="wide", page_icon="⚖️")

st.title("⚖️ BNS BRIDGE — Legal Migration Engine")
st.markdown("**Version:** 2026 Hackathon Build | **Domain:** Indian Legal Tech")

# API Key Input
api_key = st.sidebar.text_input("Gemini API Key (Optional for basic lookup, Required for AI)", type="password")

tab1, tab2, tab3 = st.tabs(["🔄 Migration Engine", "👩‍⚖️ Courtroom Simulator", "📄 Document Scanner"])

# --- TAB 1: MIGRATION ENGINE ---
with tab1:
    st.header("Migration Engine (Comparator)")
    col1, col2 = st.columns(2)
    with col1:
        act_select = st.selectbox("Old Act", ["IPC", "CrPC", "IEA"])
    with col2:
        section_input = st.text_input("Section Number (e.g., 302, 420, 154)")
        
    if st.button("Lookup 2026 Equivalent"):
        if not section_input.strip():
            st.warning("Please enter a section number.")
        else:
            with st.spinner("Checking deterministic JSON mapping..."):
                try:
                    res = requests.post(f"{API_URL}/migrate", json={
                        "act": act_select,
                        "section": section_input.strip(),
                        "api_key": api_key
                    })
                    
                    if res.status_code == 200:
                        data = res.json()
                        st.success(f"Successfully mapped to {data['new_act']} {data['new_section']}")
                        
                        # Display the verdict
                        st.markdown("### The Verdict")
                        st.text(data['verdict_text'])
                        
                    else:
                        st.error(res.json().get('detail', 'Unknown error'))
                except requests.exceptions.ConnectionError:
                    st.error("Error connecting to backend API. Is FastAPI running on port 8000?")


# --- TAB 2: COURTROOM SIMULATOR ---
with tab2:
    st.header("Courtroom Training Simulator")
    st.markdown("Practice arguments under the new 2026 BNS/BNSS framework.")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    if prompt := st.chat_input("Address the Court (e.g., 'Your Honor, under IPC 302...'):"):
        if not api_key:
            st.warning("Please enter a Gemini API Key in the sidebar to use the Simulator.")
        else:
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
                
            with st.chat_message("assistant"):
                with st.spinner("The Judge is deliberating..."):
                    try:
                        res = requests.post(f"{API_URL}/simulate", json={
                            "history": st.session_state.messages,
                            "api_key": api_key
                        })
                        if res.status_code == 200:
                            judge_reply = res.json()["response"]
                            st.markdown(judge_reply)
                            st.session_state.messages.append({"role": "assistant", "content": judge_reply})
                        else:
                            st.error(f"Error: {res.status_code}")
                    except Exception as e:
                        st.error(f"Connection Error: {str(e)}")


# --- TAB 3: DOCUMENT SCANNER ---
with tab3:
    st.header("Document Compliance Checker")
    st.markdown("Scan legal documents for outdated 'Zombie Laws' (IPC, CrPC, IEA).")
    
    doc_text = st.text_area("Paste Legal Document Text Here:", height=200)
    
    if st.button("Scan for Zombie Laws"):
        if not api_key:
            st.warning("Please enter a Gemini API Key in the sidebar to use the Scanner.")
        elif not doc_text.strip():
            st.warning("Please enter document text to scan.")
        else:
            with st.spinner("AI Scanning Document..."):
                try:
                    res = requests.post(f"{API_URL}/scan_document", json={
                        "document_text": doc_text,
                        "api_key": api_key
                    })
                    if res.status_code == 200:
                        report = res.json()["report"]
                        st.markdown("### Compliance Report")
                        st.markdown(report)
                    else:
                        st.error(f"Error: {res.status_code}")
                except Exception as e:
                    st.error(f"Connection Error: {str(e)}")
