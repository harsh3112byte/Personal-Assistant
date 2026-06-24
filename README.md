# 🌌 Harsh AI - Personal AI Operating System

Harsh AI is a production-grade, highly polished, responsive AI Personal Assistant frontend built with **Streamlit** that connects to an **n8n workflow webhook** backend. It consolidates email, calendar, task management, smart notes, and web research into a singular, glassmorphism-themed interface.

---

## 🚀 Live Demo & Deployment
This application is designed to be easily deployed to **Streamlit Cloud**. 
- **Repository Link**: [github.com/harsh3112byte/Personal-Assistant](https://github.com/harsh3112byte/Personal-Assistant)
- **Deployment Platform**: Streamlit Community Cloud

---

## 🎨 Architectural Overview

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

The Streamlit frontend manages the conversation state, provides error handling, customizes UI elements, and routes communication to the n8n webhook.

---

## ✨ Features

- **🎨 Modern Glassmorphism Design**: Sleek dark-mode aesthetic with custom shadows, refined color palettes (`#7C3AED` Primary, `#06B6D4` Secondary), and hidden default Streamlit headers and footers for a standalone app feel.
- **🔄 Resilient Retry Mechanism**: In case of timeouts or network dropouts, an error bubble appears in the chat log with a click-to-trigger **🔄 Retry** button. This automatically resubmits the failed message cleanly.
- **💡 Interactive Quick Actions**: Welcome screen showcases beautifully styled cards and instant quick action chips (`Summarize My Emails`, `Check Calendar`, `Save a Note`, `Add a Task`) that pre-fill the chat for seamless user experience.
- **🧠 Session Context Management**: Sends unique, persistent `session_id` tags per session so n8n retains memory and continuity across interactions.
- **📱 Fully Responsive Layout**: Responsive columns and components adapt smoothly to mobile, tablet, and desktop viewports.

---

## 📂 Project Structure

```
Personal-Assistant/
├── .gitignore               # Excludes sensitive environment variables & caches
├── README.md                # Project documentation
├── assistant_app/           # Main Streamlit Application Directory
│   ├── app.py               # Main UI entrypoint & conversation runner
│   ├── config.py            # Configuration settings & fallback urls
│   ├── api_client.py        # Webhook API handler & robust parser
│   ├── utils.py             # Session initialization & state reset utility
│   ├── styles.py            # Streamlit custom CSS overrides (glassmorphism cards)
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Template for environment configuration
│   └── .gitignore           # Subdirectory ignore rules
└── frontend                 # Original UI specifications & requirements doc
```

---

## ⚙️ Installation & Local Setup

### 1. Prerequisites
- Python 3.10 or higher
- Git installed on your local machine

### 2. Clone the Repository
```bash
git clone https://github.com/harsh3112byte/Personal-Assistant.git
cd Personal-Assistant
```

### 3. Install Dependencies
Navigate to the `assistant_app` folder and install packages:
```bash
cd assistant_app
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` inside `assistant_app`:
```bash
cp .env.example .env
```
Open `.env` and set your n8n webhook URL:
```env
N8N_WEBHOOK_URL=https://harshyadav.app.n8n.cloud/webhook/52285d58-2a13-4209-9918-8faf5b242e2c
```

### 5. Run the Application
Start the Streamlit development server:
```bash
streamlit run app.py
```
This will launch the app in your default browser at `http://localhost:8501`.

---

## ☁️ Deploying to Streamlit Cloud

Streamlit Community Cloud makes deployment quick and easy. Follow these steps:

1. **Push your code to GitHub** (make sure your repo is public or accessible to Streamlit).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **"New App"**.
4. Select your repository: `harsh3112byte/Personal-Assistant`.
5. Select the Branch: `main` (or `master`).
6. Set the **Main file path** to `assistant_app/app.py`.
7. **Configure Secrets**:
   - Streamlit Cloud does not read local `.env` files.
   - In the deploy setup, click on **"Advanced Settings"**.
   - Add your webhook URL under **Secrets** in TOML format:
     ```toml
     N8N_WEBHOOK_URL = "https://harshyadav.app.n8n.cloud/webhook/52285d58-2a13-4209-9918-8faf5b242e2c"
     ```
8. Click **"Deploy!"**. Your app will be live in a few minutes!
