import sys
import os
import importlib
import streamlit as st

# Page config must be the first Streamlit call
st.set_page_config(page_title="Virtual Staff Meeting", layout="centered")

# Ensure the agents package is importable from this file's directory
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

AGENTS = ["jordan", "kobe", "maya", "magic", "lisa", "dawn", "bill"]

agent_list = {}
for name in AGENTS:
    try:
        module = importlib.import_module(f"agents.{name}")
        agent_list[name.capitalize()] = module.status_report
    except ModuleNotFoundError as e:
        st.error(f"Could not load agent '{name}': {e}")

st.title("Weekly Recruiting Staff Meeting")

for name, report_func in agent_list.items():
    with st.expander(f"{name}'s Report", expanded=False):
        try:
            report_func()
        except Exception as err:
            st.error(f"Error in {name}'s report: {err}")
