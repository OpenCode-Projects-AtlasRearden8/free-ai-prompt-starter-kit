# Ollama Quickstart

Get a local LLM running in under 5 minutes.

## Prerequisites

- **macOS**: 10.15+ (Apple Silicon recommended)
- **Linux**: Ubuntu 20.04+, Debian 11+, Fedora 35+
- **Windows**: 10/11 with WSL2 recommended

## Install

### macOS
```bash
brew install ollama
```

### Linux
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows
Download installer from [ollama.com/download](https://ollama.com/download)

## Run Your First Model

```bash
# 1. Start the server (keep this terminal open)
ollama serve

# 2. In a new terminal, pull and run
ollama run llama3.2
```

You should see the model downloading (first time only), then a chat prompt:
```
>>> Send a message (/? for help)
```

Try:
```
>>> Explain AI like I'm 5
```

## Useful Models to Try

```bash
# Small, fast, good for coding
ollama run phi3:3b

# Balanced, good general purpose
ollama run llama3.2

# Code-focused
ollama run codellama:7b

# Medical/healthcare tuned
ollama run medllama2:7b
```

## Model Sizes Explained

| Tag | Params | Download | RAM Needed | Best For |
|-----|--------|----------|------------|----------|
| `llama3.2:1b` | 1B | ~1.3 GB | 2 GB | Testing, very limited hardware |
| `llama3.2:3b` | 3B | ~2 GB | 4 GB | Basic chat, simple tasks |
| `llama3.2` | 8B | ~4.7 GB | 8 GB | **Recommended default** |
| `llama3.2:70b` | 70B | ~40 GB | 48 GB | High quality, needs GPU |

## Common Commands

```bash
ollama list              # Show installed models
ollama pull llama3.2:3b  # Download specific model
ollama rm llama3.2       # Remove model
ollama show llama3.2     # Model info (template, params, etc.)
ollama ps                # Show running models
```

## Use as API Server

```bash
# Terminal 1: start server
ollama serve

# Terminal 2: test API
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2",
  "prompt": "Why is the sky blue?",
  "stream": false
}'
```

### Python Example
```python
import requests

response = requests.post('http://localhost:11434/api/generate', json={
    'model': 'llama3.2',
    'prompt': 'Write a haiku about Python',
    'stream': False
})
print(response.json()['response'])
```

### OpenAI-Compatible API
```python
import openai

client = openai.OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama'  # dummy key
)

response = client.chat.completions.create(
    model='llama3.2',
    messages=[{'role': 'user', 'content': 'Hello!'}]
)
print(response.choices[0].message.content)
```

## Customize with Modelfile

Create a `Modelfile`:
```dockerfile
FROM llama3.2
SYSTEM "You are a nurse educator. Explain medical concepts clearly for nursing students."
PARAMETER temperature 0.3
PARAMETER num_predict 200
```

Build and run:
```bash
ollama create nurse-educator -f Modelfile
ollama run nurse-educator
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `command not found` | Restart terminal, or add to PATH |
| `connection refused` | Run `ollama serve` in another terminal |
| Slow on CPU | Use smaller model (`:3b` or `:1b`) |
| Out of memory | Close other apps, use smaller model |
| Port 11434 in use | `lsof -i :11434` then kill process |

## Next Steps

- Try [Local-LLM Prompting](../cheatsheets/local-llm-prompting.md) for better results
- Explore [Hardware Requirements](../local-llm-starter-packs/hardware-requirements.md) for upgrades
- Join r/LocalLLaMA for community support

---

*Ollama is the easiest way to start. As you learn, you can explore llama.cpp, LM Studio, or fine-tuning.*