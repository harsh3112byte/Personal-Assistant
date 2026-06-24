import streamlit as st

def inject_custom_styles():
    """
    Injects custom CSS to override Streamlit defaults and create a premium,
    custom-branded AI Personal Assistant UI.
    """
    css = """
    <style>
    /* Import Google Font Inter */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Apply global font and background */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        font-family: 'Inter', sans-serif;
        background-color: #0B1120 !important;
        color: #F8FAFC !important;
    }

    /* Hide default Streamlit decoration, header, footer, and menu */
    header[data-testid="stHeader"] {
        visibility: hidden;
        height: 0px;
    }
    footer {
        visibility: hidden;
    }
    div[data-testid="stDecoration"] {
        display: none;
    }
    #MainMenu {
        visibility: hidden;
    }

    /* Style the sidebar container */
    section[data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Center and constrain main container width */
    div[data-testid="stAppViewBlockContainer"] {
        max-width: 800px !important;
        padding-top: 2rem !important;
        padding-bottom: 7rem !important;
    }

    /* Style chat message container */
    div[data-testid="stChatMessage"] {
        border-radius: 12px !important;
        padding: 1.25rem !important;
        margin-bottom: 1.25rem !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25) !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        animation: fadeIn 0.4s ease-out forwards;
    }

    /* User Message custom styles */
    div[data-testid="stChatMessage"][data-test-avatar="user"] {
        background-color: rgba(124, 58, 237, 0.08) !important; /* Slate-purple gradient-like */
        border-left: 4px solid #7C3AED !important;
    }

    /* Assistant Message custom styles */
    div[data-testid="stChatMessage"][data-test-avatar="assistant"] {
        background-color: rgba(15, 23, 42, 0.6) !important; /* Dark Slate */
        border-left: 4px solid #06B6D4 !important;
    }

    /* Micro-animation for new messages */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Custom styles for action chips & normal buttons */
    div.stButton > button {
        background-color: rgba(30, 41, 59, 0.7) !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 20px !important;
        padding: 0.5rem 1.25rem !important;
        transition: all 0.2s ease !important;
        font-size: 0.9rem !important;
        width: 100% !important;
        text-align: center !important;
    }

    div.stButton > button:hover {
        background-color: #7C3AED !important;
        border-color: #7C3AED !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(124, 58, 237, 0.3) !important;
        color: white !important;
    }
    
    div.stButton > button:active {
        transform: translateY(0px) !important;
    }

    /* Style the chat input sticky container background */
    div[data-testid="stChatInput"] {
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        background-color: #0F172A !important;
        box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Make chat input text area look premium */
    div[data-testid="stChatInput"] textarea {
        color: #F8FAFC !important;
        font-size: 0.95rem !important;
    }

    /* Card styling for the home grid */
    .feature-card {
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: left;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        height: 100%;
    }
    
    .feature-card:hover {
        transform: translateY(-4px);
        border-color: rgba(6, 182, 212, 0.4);
        box-shadow: 0 8px 24px rgba(6, 182, 212, 0.15);
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.75rem;
    }
    
    .feature-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #F8FAFC;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        font-size: 0.85rem;
        color: #94A3B8;
        line-height: 1.4;
    }

    /* Connection Dot Styles */
    .status-dot {
        height: 10px;
        width: 10px;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
    }
    
    .status-green {
        background-color: #10B981;
        box-shadow: 0 0 8px #10B981;
    }
    
    .status-red {
        background-color: #EF4444;
        box-shadow: 0 0 8px #EF4444;
    }

    /* User sidebar text styling */
    .sidebar-label {
        font-size: 0.8rem;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 1rem;
        margin-bottom: 0.25rem;
        font-weight: 600;
    }
    
    .sidebar-value {
        font-size: 0.95rem;
        color: #E2E8F0;
        font-weight: 500;
        margin-bottom: 0.75rem;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
