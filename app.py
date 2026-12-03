"""Streamlit interface for the Spartacus dental benefits agent."""

import os
import streamlit as st

from agent import execute_plan
from language_planner import run_request
from feedback_policy import (
    new_policy,
    choose_style,
    record_feedback,
    format_response,
)


st.set_page_config(
    page_title="Spartacus Dental Agent",
    page_icon="🦷",
    layout="centered",
)

st.title("🦷 Spartacus Dental Agent")
st.write("Explore fictional dental benefits and estimated patient costs.")
st.warning(
    "Educational demo using fictional plans. No real policy verification, "
    "diagnosis, or coverage guarantees. Do not enter personal patient data."
)

if "memory" not in st.session_state:
    st.session_state.memory = {}
if "policy" not in st.session_state:
    st.session_state.policy = new_policy()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "latest_result" not in st.session_state:
    st.session_state.latest_result = None
if "rated" not in st.session_state:
    st.session_state.rated = False

with st.sidebar:
    st.header("Settings")
    demo_mode = st.checkbox("Scripted demo mode", value=True)
    st.caption(
        "Demo mode uses a predefined plan without an AI call. "
        "Turn it off to interpret typed requests with OpenAI."
    )

    api_key = st.text_input(
        "OpenAI API key",
        type="password",
        help="Used for this session. Never commit your key to GitHub.",
    )

    if st.button("Reset conversation and feedback"):
        for name in (
            "memory", "policy", "messages", "latest_result", "rated"
        ):
            st.session_state.pop(name, None)
        st.rerun()

    st.subheader("Feedback memory")
    st.json(st.session_state.policy)
    st.caption("Conversation and feedback reset when the session ends.")

st.caption(
    "Supported fictional plans: Demo Basic and Demo Plus. "
    "Procedures: D1110 cleaning, D2391 filling, D2740 crown."
)

if demo_mode:
    st.info("Scripted mode: these examples do not test AI interpretation.")
    selected_plan = st.selectbox(
        "Fictional plan", ["Demo Basic", "Demo Plus"]
    )

    if st.button("Run scripted crown estimate"):
        plan = {
            "action": "estimate",
            "plan_name": selected_plan,
            "procedure_code": "D2740",
            "allowed_amount": 1000,
            "deductible_remaining": 50,
            "annual_max_remaining": 1500,
        }
        outcome = execute_plan(plan)
        outcome["plan"] = plan
        st.session_state.pending = (
            f"Scripted crown estimate under {selected_plan}", outcome
        )
else:
    st.write(
        "**Example:** Estimate a crown under Demo Basic. The allowed amount "
        "is $1,000, my remaining deductible is $50, and my remaining "
        "annual maximum is $1,500."
    )

    with st.form("request_form"):
        request = st.text_input("Your request", max_chars=2000)
        submitted = st.form_submit_button("Ask Spartacus")

    if submitted:
        key = api_key or os.getenv("OPENAI_API_KEY")

        if not request.strip():
            st.error("Please enter a request.")
        elif not key:
            st.error("Enter an API key in the sidebar, or use scripted demo mode.")
        else:
            from openai import OpenAI

            with st.spinner("Planning and checking tools..."):
                try:
                    client = OpenAI(
                        api_key=key, timeout=30.0, max_retries=0
                    )
                    outcome = run_request(
                        request,
                        memory=st.session_state.memory,
                        client=client,
                    )
                    st.session_state.pending = (request, outcome)
                except Exception:
                    st.error("Could not connect. Check your API configuration.")

if "pending" in st.session_state:
    request, outcome = st.session_state.pop("pending")
    style = choose_style(st.session_state.policy)
    answer = format_response(outcome, style)

    st.session_state.memory = outcome["memory"]
    st.session_state.latest_result = outcome
    st.session_state.latest_style = style
    st.session_state.rated = False
    st.session_state.messages.extend([
        {"role": "user", "text": request},
        {"role": "assistant", "text": answer},
    ])

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["text"])

latest = st.session_state.latest_result

if latest is not None:
    with st.expander("Plan and tool activity"):
        st.json(latest.get("plan", {}))
        for step in latest["trace"]:
            st.write(f"- {step}")

    if latest["ok"]:
        st.caption(
            f"Explanation style: {st.session_state.latest_style}. "
            "Was this explanation helpful?"
        )
        yes, no = st.columns(2)

        helpful = yes.button(
            "Helpful", disabled=st.session_state.rated
        )
        unhelpful = no.button(
            "Not helpful", disabled=st.session_state.rated
        )

        if helpful or unhelpful:
            st.session_state.policy = record_feedback(
                st.session_state.policy,
                st.session_state.latest_style,
                helpful,
            )
            st.session_state.rated = True
            st.rerun()
