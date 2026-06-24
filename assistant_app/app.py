import streamlit as st

# 1. Page Configuration (Must be the first Streamlit command)
from config import PAGE_TITLE, PAGE_ICON
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="centered",
    initial_sidebar_state="expanded"
)

# 2. Import custom modules
from styles import inject_custom_styles
from utils import init_session_state, get_iso_timestamp, clear_conversation
from api_client import send_message_to_webhook

# 3. Inject CSS styles and initialize session state
inject_custom_styles()
init_session_state()

# Helper for quick action chips
def handle_quick_action(action_text: str):
    st.session_state.temp_user_input = action_text

# Confirmation dialog for clearing conversation
@st.dialog("Clear Conversation?")
def confirm_clear_dialog():
    st.write("Are you sure you want to clear your conversation history? This cannot be undone.")
    st.write("")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes, Clear", type="primary", use_container_width=True, key="confirm_clear_yes"):
            clear_conversation()
            st.rerun()
    with col2:
        if st.button("Cancel", use_container_width=True, key="confirm_clear_no"):
            st.rerun()

# 4. Sidebar Layout
with st.sidebar:
    st.markdown("<h2 style='color: #7C3AED; font-weight: 700; margin-top: 1rem; margin-bottom: 0.1rem;'>Harsh AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8; font-size: 0.85rem; margin-bottom: 2rem;'>Personal AI Operating System</p>", unsafe_allow_html=True)
    
    st.markdown("<hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.05); margin-bottom: 1.5rem;'/>", unsafe_allow_html=True)
    
    # Connection status indicator
    status = st.session_state.connection_status
    if status == "healthy":
        status_html = '<span class="status-dot status-green"></span>Active / Healthy'
    else:
        status_html = '<span class="status-dot status-red"></span>Connection Failed'
        
    st.markdown('<p class="sidebar-label">Connection Status</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="sidebar-value">{status_html}</p>', unsafe_allow_html=True)
    
    # Session start time
    st.markdown('<p class="sidebar-label">Session Started</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="sidebar-value">{st.session_state.start_time}</p>', unsafe_allow_html=True)
    
    # Message count (counting user messages)
    msg_count = len([m for m in st.session_state.messages if m["role"] == "user"])
    st.markdown('<p class="sidebar-label">Messages Sent</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="sidebar-value">{msg_count}</p>', unsafe_allow_html=True)
    
    st.markdown("<hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.05); margin-top: 1.5rem; margin-bottom: 1.5rem;'/>", unsafe_allow_html=True)
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", key="clear_chat_sidebar", use_container_width=True):
        confirm_clear_dialog()

# 5. Main Area & Empty State Screen
if not st.session_state.messages:
    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; color: #7C3AED; font-weight: 800; font-size: 2.5rem; margin-bottom: 0.5rem;'>Harsh AI</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; font-weight: 500; font-size: 1.25rem; color: #E2E8F0; margin-bottom: 0.5rem;'>Your Personal AI Operating System</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 0.95rem; margin-bottom: 2.5rem; max-width: 600px; margin-left: auto; margin-right: auto;'>Manage Emails, Calendar, Tasks, Notes and Knowledge from one intelligent assistant.</p>", unsafe_allow_html=True)
    
    # Grid for Capabilities
    st.markdown("""
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.25rem; margin-bottom: 2.5rem;">
        <div class="feature-card">
            <div class="feature-icon">📧</div>
            <div class="feature-title">Gmail Assistant</div>
            <div class="feature-desc">Read, summarize your inbox, and draft premium automated email replies.</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📅</div>
            <div class="feature-title">Calendar Assistant</div>
            <div class="feature-desc">Create events, query schedules, and organize your daily agenda.</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📝</div>
            <div class="feature-title">Task Manager</div>
            <div class="feature-desc">Add tasks, prioritize deadlines, and update completions on the fly.</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Web Search & Notes</div>
            <div class="feature-desc">Research the live web and compile responses into smart summaries.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<p style='text-align: center; font-weight: 600; font-size: 0.8rem; color: #64748B; letter-spacing: 0.05em; margin-bottom: 1rem;'>QUICK ACTIONS</p>", unsafe_allow_html=True)
    
    # Quick action buttons (Suggestion Chips)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("📧 Summarize Inbox", key="chip_email", use_container_width=True):
            handle_quick_action("Summarize My Emails")
            st.rerun()
    with col2:
        if st.button("📅 Check Calendar", key="chip_cal", use_container_width=True):
            handle_quick_action("Check Calendar")
            st.rerun()
    with col3:
        if st.button("📝 Save a Note", key="chip_note", use_container_width=True):
            handle_quick_action("Save Note")
            st.rerun()
    with col4:
        if st.button("➕ Add a Task", key="chip_task", use_container_width=True):
            handle_quick_action("Add Task")
            st.rerun()

# 6. Chat Render Loop (For rendering history)
for idx, msg in enumerate(st.session_state.messages):
    role = msg["role"]
    content = msg["content"]
    timestamp = msg.get("timestamp", "")
    is_error = msg.get("is_error", False)
    
    avatar = "🤖" if role == "assistant" else "👤"
    
    with st.chat_message(role, avatar=avatar):
        st.write(content)
        if timestamp:
            st.caption(f"Sent at: {timestamp}")
            
        # Display retry button inside error bubble if this was the last response
        if is_error:
            # If the user message is the one right before this error message
            if idx > 0 and st.session_state.messages[idx - 1]["role"] == "user":
                user_msg = st.session_state.messages[idx - 1]["content"]
                if st.button("🔄 Retry", key=f"retry_{idx}", use_container_width=False):
                    # Remove both user and assistant error message to re-submit cleanly
                    st.session_state.temp_user_input = user_msg
                    st.session_state.messages.pop(idx)      # remove assistant error msg
                    st.session_state.messages.pop(idx - 1)  # remove user msg
                    st.rerun()

# 7. Accept User Input
user_input = st.chat_input("Ask Harsh AI anything...")

# Detect input (either from chat_input or custom chip click)
input_to_process = None
if user_input:
    input_to_process = user_input
elif "temp_user_input" in st.session_state and st.session_state.temp_user_input:
    input_to_process = st.session_state.temp_user_input
    # Clear temp state immediately
    st.session_state.temp_user_input = None

if input_to_process and input_to_process.strip():
    # 1. Append user message to history
    user_time = get_iso_timestamp()
    st.session_state.messages.append({
        "role": "user",
        "content": input_to_process,
        "timestamp": user_time
    })
    
    # 2. Render user message in UI
    with st.chat_message("user", avatar="👤"):
        st.write(input_to_process)
        st.caption(f"Sent at: {user_time}")
        
    # 3. Call Webhook backend and show spinner
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            response = send_message_to_webhook(input_to_process, st.session_state.session_id)
            
        assist_time = get_iso_timestamp()
        
        if response["success"]:
            st.session_state.connection_status = "healthy"
            reply_text = response["reply"]
            st.write(reply_text)
            st.caption(f"Sent at: {assist_time}")
            
            st.session_state.messages.append({
                "role": "assistant",
                "content": reply_text,
                "timestamp": assist_time,
                "is_error": False
            })
        else:
            st.session_state.connection_status = "failed"
            error_msg = response["error_msg"]
            st.error(error_msg)
            
            st.session_state.messages.append({
                "role": "assistant",
                "content": error_msg,
                "timestamp": assist_time,
                "is_error": True
            })
            
    # Force a rerun to clean up layout and refresh sidebar metrics
    st.rerun()
