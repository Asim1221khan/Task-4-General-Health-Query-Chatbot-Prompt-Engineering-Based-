"""
app.py
------
Main Streamlit application entry point for HealthBot AI.

Architecture overview:
  app.py                → Orchestrates the UI flow and state
  chatbot/              → LLM calls, prompts, safety logic
  ui/                   → UI components and CSS
  config/settings.py    → App-wide configuration
  utils/helpers.py      → Shared utility functions

Run with:
    streamlit run app.py
"""

import streamlit as st

# ── Page Config — MUST be the very first Streamlit call ──
st.set_page_config(
    page_title="HealthBot AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://www.nhs.uk",
        "Report a bug": None,
        "About": (
            "**HealthBot AI** — General Health Information Assistant\n\n"
            "⚠️ This tool provides general health information only. "
            "Always consult a licensed healthcare professional for medical advice."
        ),
    },
)

# ── Internal Imports ──
from ui.ui_design import (
    load_css,
    render_header,
    render_welcome,
    render_message,
    render_typing_indicator,
    render_sidebar,
    render_error,
    render_info,
    get_current_time,
)
from chatbot.safety_filter import check_safety, is_off_topic
from chatbot.prompt_engine import get_off_topic_response
from chatbot.llm_handler import get_llm_response
from utils.helpers import (
    sanitise_input,
    is_empty_input,
    init_session_state,
    validate_api_keys,
    markdown_to_html,
    get_timestamp,
    get_logger,
)
from config.settings import (
    OPENAI_API_KEY,
    HF_API_TOKEN,
    ENABLE_SAFETY_FILTER,
    APP_TITLE,
)

# ── Logger ──
logger = get_logger("app")

# ============================================================
# 1. Inject Custom CSS
# ============================================================
load_css()

# ============================================================
# 2. Initialise Session State
# ============================================================
init_session_state({
    "chat_history": [],          # List of {role, content, timestamp} dicts
    "quick_question": "",        # Set by sidebar quick-question buttons
    "processing": False,         # Prevents double-sends
    "message_count": 0,          # Total messages sent this session
})

# ============================================================
# 3. Render Sidebar
# ============================================================
render_sidebar(st.session_state["chat_history"])

# ============================================================
# 4. Render Header
# ============================================================
render_header()

# ============================================================
# 5. API Key Warning Banner
# ============================================================
key_status = validate_api_keys(OPENAI_API_KEY, HF_API_TOKEN)

if not key_status["any_valid"]:
    st.warning(
        "⚙️ **Setup Required:** No API keys detected. "
        "Please add your `OPENAI_API_KEY` or `HF_API_TOKEN` to a `.env` file. "
        "See `README.md` for instructions.",
        icon="⚠️",
    )

# ============================================================
# 6. Chat Display Area
# ============================================================
chat_container = st.container()

with chat_container:
    if not st.session_state["chat_history"]:
        # ── Show welcome screen when no messages exist ──
        render_welcome()
    else:
        # ── Render all messages in history ──
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        for message in st.session_state["chat_history"]:
            content_html = markdown_to_html(message["content"])
            render_message(
                role=message["role"],
                content=content_html,
                timestamp=message.get("timestamp", ""),
            )
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# 7. Input Area
# ============================================================
st.divider()

# If a quick question was triggered from the sidebar, pre-fill input
quick_q = st.session_state.get("quick_question", "")

col_input, col_btn = st.columns([5, 1])

with col_input:
    user_input = st.text_input(
        label="Ask a health question",
        label_visibility="collapsed",
        placeholder="e.g. What causes a sore throat?",
        value=quick_q,
        key="user_input_field",
        help="Type your health question and press Enter or click Ask",
    )

with col_btn:
    send_clicked = st.button(
        "Ask 💬",
        type="primary",
        use_container_width=True,
        disabled=st.session_state["processing"],
    )

# Clear the quick question after it's been populated
if quick_q:
    st.session_state["quick_question"] = ""


# ============================================================
# 8. Message Processing Pipeline
# ============================================================

def process_message(raw_input: str) -> None:
    """
    Full pipeline for a single user message:
      1. Sanitise input
      2. Validate input is non-empty
      3. Run safety filter
      4. If safe → call LLM
      5. Update session state with both messages
      6. Rerun to refresh the UI
    """
    # Step 1 — Sanitise
    clean_input = sanitise_input(raw_input)

    # Step 2 — Validate
    if is_empty_input(clean_input):
        render_info("Please type a health question before clicking Ask.")
        return

    ts = get_timestamp()

    # Add user message to history immediately
    st.session_state["chat_history"].append({
        "role": "user",
        "content": clean_input,
        "timestamp": ts,
    })
    st.session_state["processing"] = True

    logger.info(f"User message: {clean_input[:80]}…")

    # Step 3 — Safety check
    bot_response = None

    if ENABLE_SAFETY_FILTER:
        safety_result = check_safety(clean_input)

        if safety_result["is_risky"]:
            bot_response = safety_result["safe_response"]
            logger.info(
                f"Safety triggered — category: {safety_result['category']}, "
                f"score: {safety_result['risk_score']}"
            )

    # Step 4 — Off-topic check
    if bot_response is None and is_off_topic(clean_input):
        bot_response = get_off_topic_response()

    # Step 5 — Call LLM (if no pre-canned response)
    if bot_response is None:
        try:
            bot_response = get_llm_response(
                user_message=clean_input,
                chat_history=st.session_state["chat_history"][:-1],  # exclude current user msg
            )
        except RuntimeError as e:
            bot_response = None
            error_msg = str(e)
            logger.error(f"LLM error: {error_msg}")

            # Show error and append an error note to chat
            st.session_state["chat_history"].append({
                "role": "assistant",
                "content": (
                    f"⚠️ I encountered a technical issue and couldn't process your request.\n\n"
                    f"**Error:** {error_msg}\n\n"
                    f"Please check your API keys in `.env` and try again."
                ),
                "timestamp": get_timestamp(),
            })

    # Step 6 — Append bot response
    if bot_response is not None:
        st.session_state["chat_history"].append({
            "role": "assistant",
            "content": bot_response,
            "timestamp": get_timestamp(),
        })
        st.session_state["message_count"] += 1

    st.session_state["processing"] = False

    # Step 7 — Rerun to refresh display
    st.rerun()


# Trigger processing on Enter (text_input submission) or button click
if (send_clicked or user_input) and user_input.strip() and not st.session_state["processing"]:
    # Guard: only process if input is different from the last user message
    history = st.session_state["chat_history"]
    last_user_msg = next(
        (m["content"] for m in reversed(history) if m["role"] == "user"), None
    )
    if user_input.strip() != last_user_msg:
        process_message(user_input)


# ============================================================
# 9. Footer
# ============================================================
st.markdown(
    """
    <div style="text-align:center;padding:2rem 0 1rem;
                font-size:0.75rem;color:#94A3B8;">
        🩺 HealthBot AI · General Health Information Only ·
        Not a substitute for professional medical advice
    </div>
    """,
    unsafe_allow_html=True,
)
