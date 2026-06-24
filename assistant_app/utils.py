import uuid
import streamlit as st
from datetime import datetime

def get_iso_timestamp() -> str:
    """Returns the current formatted UTC timestamp."""
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

def init_session_state():
    """Initializes all required session state variables if they do not exist."""
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
        
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    if "connection_status" not in st.session_state:
        st.session_state.connection_status = "healthy"  # "healthy" or "failed"
        
    if "start_time" not in st.session_state:
        st.session_state.start_time = datetime.now().strftime("%I:%M %p")

def clear_conversation():
    """Wipes the message history and resets the connection status."""
    st.session_state.messages = []
    st.session_state.connection_status = "healthy"
