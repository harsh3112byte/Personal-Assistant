import os
import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Fallback default webhook URL for local development
DEFAULT_WEBHOOK_URL = "https://harshyadav.app.n8n.cloud/webhook/52285d58-2a13-4209-9918-8faf5b242e2c"

# Final Webhook URL loaded dynamically from Streamlit Secrets or Environment
N8N_WEBHOOK_URL = DEFAULT_WEBHOOK_URL
try:
    if "N8N_WEBHOOK_URL" in st.secrets:
        N8N_WEBHOOK_URL = st.secrets["N8N_WEBHOOK_URL"]
    else:
        N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", DEFAULT_WEBHOOK_URL)
except Exception:
    N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", DEFAULT_WEBHOOK_URL)

# Request timeout in seconds
WEBHOOK_TIMEOUT = 30.0

# Streamlit App Configurations
PAGE_TITLE = "Harsh AI"
PAGE_ICON = "🤖"

