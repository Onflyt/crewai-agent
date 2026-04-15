# Onflyt CrewAI Agent Template

Multi-agent crew powered by [CrewAI](https://crewai.com) framework.

## How It Works

```
Research → Analyze → Write → Edit
    ↓         ↓        ↓       ↓
Researcher Analyst Writer Editor
```

## Features

- **4-Agent Crew** - Researcher, Analyst, Writer, Editor
- **CrewAI Framework** - Production-ready multi-agent orchestration
- **Sequential Process** - Tasks run in order
- **Web Search** - SerperDevTool for research (OpenAI only)
- **Multi-Provider** - OpenAI or Ollama (local)
- **YAML Config** - Easy agent/task customization
- **FastAPI Backend** - REST API for crew execution

## Quick Start

### 1. Install Dependencies

```bash
pip install crewai crewai-tools fastapi uvicorn pydantic httpx pyyaml
```

### 2. Choose Your Provider

**OpenAI (Cloud):**

```bash
echo "OPENAI_API_KEY=sk-..." > .env
```

**Ollama (Local, Free):**

```bash
echo "USE_OLLAMA=1" > .env
echo "MODEL=qwen2.5:3b" >> .env
```

### 3. Run

```bash
uvicorn src.main:app --reload --port 8080 --env-file .env
```

## API Endpoints

```bash
# Health check
curl http://localhost:8080/health

# Run crew
curl -X POST http://localhost:8080/chat \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI agents"}'

# Get result
curl http://localhost:8080/chat/{thread_id}
```

## Environment Variables

| Variable         | Required | Default                | Description           |
| ---------------- | -------- | ---------------------- | --------------------- |
| `OPENAI_API_KEY` | Yes\*    | -                      | OpenAI API key        |
| `USE_OLLAMA`     | Yes\*    | -                      | Set to `1` for Ollama |
| `MODEL`          | No       | gpt-4o / qwen2.5:3b    | Model name            |
| `SERPER_API_KEY` | No       | -                      | For web search        |
| `OLLAMA_HOST`    | No       | http://localhost:11434 | Ollama server         |

## Ollama Setup

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull model
ollama pull qwen2.5:3b

# Start server
ollama serve
```

## Customize Crew

Edit `src/config/agents.yaml` and `src/config/tasks.yaml`:

```yaml
# agents.yaml
my_agent:
  role: My Role
  goal: My goal
  backstory: My backstory
```

## Project Structure

```
crewai-agent/
├── src/
│   ├── main.py           # FastAPI app
│   ├── crew.py          # Crew definitions
│   ├── schemas.py       # Pydantic models
│   └── config/
│       ├── agents.yaml   # 4 agents
│       └── tasks.yaml   # 4 tasks
├── pyproject.toml
├── .env.example
├── onflyt.json
└── README.md
```

## Deploy on Onflyt

```bash
onflyt login
onflyt init --template crewai-agent
onflyt deploy
```

Then set `OPENAI_API_KEY` in your project settings.

## License

MIT
