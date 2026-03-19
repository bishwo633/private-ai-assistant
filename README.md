# 🛡️ Private AI Assistant with Ollama + Discord

A self‑hosted AI assistant designed to run **privately** on your own VPS.  
This project integrates [Ollama](https://ollama.ai) for local LLM inference, a **FastAPI backend** for workflow orchestration, and a **Discord bot** for daily task automation.  

No external company servers. No data leaks. 100% under your control.

---

## ✨ Features
- **Privacy First**: All data stays on your VPS.
- **Ollama Backend**: Run open‑source models like LLaMA, Mistral, or Gemma locally.
- **Workflow Automation**: Define repetitive tasks (summaries, reminders, scraping).
- **Discord Integration**: Get daily updates directly in your server.
- **Cron Scheduling**: Automate workflows every morning.
- **Modular Design**: Easy to extend with new workflows and integrations.

---

## 🖥️ ASCII Architecture Diagram

```ascii
                +-------------------+
                |   VPS Server      |
                |-------------------|
                |  LLM Backend      |
                | (Open-source AI)  |
                +---------+---------+
                          |
                          v
                +-------------------+
                |   API Layer       |
                | (REST/WebSocket)  |
                +---------+---------+
                          |
          +---------------+---------------+
          |                               |
          v                               v
+-------------------+           +-------------------+
| Workflow Engine   |           | Discord Bot       |
| (Python/Node,     |           | (discord.py/js)   |
| cron/n8n/Airflow) |           | Posts tasks daily |
+-------------------+           +-------------------+
          |                               |
          +---------------+---------------+
                          |
                          v
                +-------------------+
                |   User Dashboard  |
                | (Discord Channel) |
                +-------------------+
```

---

## 📂 Project Structure
```
private-ai-assistant/
├── README.md
├── docker-compose.yml
├── backend/
│   ├── app.py              # FastAPI server exposing Ollama endpoints
│   ├── requirements.txt
│   └── workflows/
│       ├── summarize.py    # Example workflow
│       └── tasks.py        # Custom repetitive tasks
├── discord-bot/
│   ├── bot.py              # Discord bot integration
│   ├── requirements.txt
└── scripts/
└── cron.sh             # Example cron job runner
```
---

## 🚀 Quickstart

### 1. Install Ollama
Follow the official [Ollama installation guide](https://ollama.ai/download).  
Verify installation:
```bash
ollama run llama2 "Hello world"
```

### 2. Clone Repo
```bash
git clone https://github.com/bishwo633/private-ai-assistant.git
cd private-ai-assistant
```

### 3. Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 4. Discord Bot Setup
- Create a bot in Discord Developer Portal (discord.com in Bing).
- Copy the Bot Token and Channel ID.
- Export environment variables:
```bash
export DISCORD_TOKEN="your-bot-token"
export DISCORD_CHANNEL_ID="123456789012345678"
```
- Run bot
```bash
cd discord-bot
pip install -r requirements.txt
python bot.py
```

### 5. Automate with Cron
```bash
crontab -e
```
- Add
```bash
0 7 * * * /path/to/private-ai-assistant/scripts/cron.sh
```
This runs the bot every morning at 7 AM.

---

## ⚙️  Example Workflow

- backend/workflows/summarize.py
```python
import subprocess

def summarize_tasks():
    text = "Daily tasks: review code, check emails, update docs."
    result = subprocess.run(
        ["ollama", "run", "llama2", f"Summarize: {text}"],
        capture_output=True, text=True
    )
    return result.stdout
```
- discord-bot/bot.py will call this workflow and post results to your Discord channel.

---

## 🔒 Security Notes

- Always run behind HTTPS (use Nginx + Certbot).
- Store secrets (Discord token, API keys) in environment variables.
- Restrict API access with firewall rules or authentication middleware.

---

## 🛠️ Extending
- Add new workflows in backend/workflows/.
- Expose them via FastAPI routes in app.py.
- Call them from the Discord bot or cron jobs.
- Swap models easily by changing the Ollama command.

---

## 🔑 
