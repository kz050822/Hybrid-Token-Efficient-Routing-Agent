# 🤖 Hybrid Token-Efficient Routing Agent
> AMD Developer Hackathon: ACT II — Track 1

An intelligent AI routing agent that minimizes Fireworks AI API token usage by automatically deciding whether to run each task **locally (free)** or via the **Fireworks AI API (paid)**.

---

## 🧠 How It Works

```
Task Input → Router → Local Model (free)  → Output
                   ↘ Fireworks AI (paid) → Output
```

The **Router** classifies each task by complexity in real time:
- Simple tasks → handled locally at zero token cost
- Complex tasks → escalated to Fireworks AI API only when necessary

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/your-team/hybrid-routing-agent
cd hybrid-routing-agent
```

### 2. Set up environment
```bash
cp .env.example .env
# Edit .env and add your FIREWORKS_API_KEY
```

### 3. Run with Docker (recommended)
```bash
docker-compose up --build
```

### 4. Run locally
```bash
pip install -r requirements.txt
ollama pull llama3.2:3b
python src/main.py
```

### 5. Run eval
```bash
python eval/eval.py
```

---

## 📁 Project Structure

```
hybrid-routing-agent/
├── src/
│   ├── main.py               # Agent loop
│   ├── router.py             # Routing logic
│   ├── local_model.py        # Local model handler
│   └── fireworks_client.py   # Fireworks AI API
├── eval/
│   └── eval.py               # Accuracy + token benchmarks
├── docs/                     # Slides and presentation assets
├── tests/                    # Unit tests
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🛠️ Tech Stack
- **Local Model:** Ollama + Llama 3.2 3B
- **Remote Model:** Fireworks AI API
- **Router:** Python classifier (keyword + complexity signals)
- **Infra:** Docker, Python 3.11, AMD Developer Cloud

---

## 👥 Team
Built for AMD Developer Hackathon: ACT II
