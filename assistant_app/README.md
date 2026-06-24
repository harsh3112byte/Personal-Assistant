# Harsh AI - Personal Assistant UI

Harsh AI is a production-grade, highly polished, responsive AI Personal Assistant frontend built with **Streamlit** that connects to an **n8n workflow webhook** backend. It allows managing emails, calendar events, tasks, notes, and research from one clean interface.

## Architecture Overview

```
┌─────────────────────────────────┐
│        Streamlit Frontend       │
│                                 │
│  (Session Management, custom    │
│   glassmorphism UI & styling)    │
└────────────────┬────────────────┘
                 │
                 │ POST /webhook/52285d58-2a13-4209-9918-8faf5b242e2c
                 ▼
┌─────────────────────────────────┐
│       n8n Webhook Backend       │
│                                 │
│ (Integrates Gmail, Calendar,    │
│  Task manager, Web search)      │
└─────────────────────────────────┘
```

The Streamlit frontend coordinates conversation states, manages error boundaries, customizes standard styling, and communicates with the n8n webhook backend.

---

## File Structure

```
assistant_app/
├── app.py           # Main Streamlit UI entrypoint
├── config.py        # Webhook URL configuration & timeouts
├── api_client.py    # n8n webhook HTTP client & response parsing
├── utils.py         # Helper functions (session state, conversation clearing)
├── styles.py        # Custom CSS overrides injected into Streamlit
├── requirements.txt # Python package dependencies
├── .env.example     # Environment template
└── .gitignore       # Git ignore rules
```

---

## Installation & Setup

### 1. Prerequisites
Ensure you have Python 3.10+ installed.

### 2. Install Dependencies
Navigate into the `assistant_app` folder and install requirements:
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Inside `.env`, configure your target n8n webhook:
```env
N8N_WEBHOOK_URL=https://harshyadav.app.n8n.cloud/webhook/52285d58-2a13-4209-9918-8faf5b242e2c
```

### 4. Running the App
Run the application using Streamlit:
```bash
streamlit run app.py
```
This will automatically open the app in your default browser (usually at `http://localhost:8501`).

---

## Core Features Included

1. **Custom Styling Override**: Standard Streamlit branding elements (header, footer, menu) are hidden to provide a sleek, premium dark-mode custom-branded experience.
2. **Defensive Response Parsing**: Decodes and maps n8n JSON output fields dynamically, gracefully recovering even if structured outputs mismatch or return generic strings.
3. **Session Context Management**: Sends unique, persistent `session_id` tags per browser tab/session so n8n maintains long-term conversational memory.
4. **Resilient Retry Mechanism**: In case of a timeout or network disconnect, an error notification is shown with a dynamic **🔄 Retry** button inside the chat log, which automatically re-triggers the specific failed message payload.
5. **Interactive Quick Actions**: Welcome page presents glassmorphism feature cards along with styled clickable quick action chips to submit template assistant requests instantly.
