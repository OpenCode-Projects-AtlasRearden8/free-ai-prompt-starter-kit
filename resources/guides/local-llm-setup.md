# Local LLM Setup Guide

Run AI models on your own hardware — private, free, and offline.

## Why Run Models Locally?

| Benefit | Description |
|---------|-------------|
| **Privacy** | Your data never leaves your machine |
| **Cost** | Free after hardware — no API fees |
| **Offline** | Works on planes, in secure facilities |
| **Customization** | Fine-tune, quantize, experiment freely |
| **Control** | No rate limits, no content filters |

## Hardware Requirements Quick Reference

| Model Size | RAM (min) | Recommended RAM | GPU VRAM (for speed) |
|------------|-----------|-----------------|----------------------|
| 1B - 3B | 4 GB | 8 GB | 4 GB |
| 7B | 8 GB | 16 GB | 8 GB |
| 13B | 16 GB | 24 GB | 10-12 GB |
| 30B+ | 32 GB+ | 64 GB+ | 24 GB+ |

*CPU-only works but is slower. Apple Silicon (M1/M2/M3) unified memory is excellent for this.*

## Option 1: Ollama (Easiest Start)

### Install
```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from https://ollama.com/download
```

### Run Your First Model
```bash
# Start the server (run in one terminal)
ollama serve

# In another terminal, pull and run a model
ollama run llama3.2
```

### Useful Commands
```bash
ollama list              # Show installed models
ollama pull llama3.2:3b  # Pull specific size
ollama run llama3.2 "Explain AI like I'm 5"
ollama show llama3.2     # Model info
```

## Option 2: LM Studio (GUI)

Download from [lmstudio.ai](https://lmstudio.ai) — visual interface for browsing, downloading, and chatting with local models.

- Built-in model search
- Chat interface with system prompts
- Local server for API compatibility

## Option 3: llama.cpp (Maximum Control)

For advanced users wanting full control over quantization, GPU layers, and server settings.

```bash
# Build from source (Linux/macOS)
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
make

# Or use pre-built binaries from releases page
```

### Download a Quantized Model
```bash
# From Hugging Face (GGUF format)
wget https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF/resolve/main/llama-2-7b-chat.q4_K_M.gguf

# Run
./llama.cpp/main -m llama-2-7b-chat.q4_K_M.gguf -p "Hello"
```

## Understanding Quantization

Models are "quantized" to run on less memory. Format: `q4_K_M` = 4-bit quantization, K-quant method, medium size.

| Quantization | Quality | Size (7B) | Speed |
|--------------|---------|-----------|-------|
| q8_0 | Near original | ~7 GB | Slow |
| q5_K_M | Excellent | ~5 GB | Medium |
| q4_K_M | Very good | ~4 GB | Fast |
| q3_K_M | Good | ~3 GB | Faster |
| q2_K | Usable | ~2.5 GB | Fastest |

**Start with q4_K_M or q5_K_M for best balance.**

## API Compatibility

All three options can run OpenAI-compatible local servers:

```bash
# Ollama
ollama serve  # Runs on http://localhost:11434

# llama.cpp server
./llama.cpp/server -m model.gguf -c 4096 --host 0.0.0.0 --port 8080

# LM Studio: enable "Local Server" in settings
```

Then use standard OpenAI SDK:
```python
import openai
client = openai.OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
response = client.chat.completions.create(model="llama3.2", messages=[...])
```

## Choosing Your First Model

| Use Case | Recommended Model |
|----------|-------------------|
| General chat, coding | llama3.2, phi3, qwen2.5 |
| Medical/health | MedLlama, BioMistral |
| Code generation | codellama, deepseek-coder, starcoder2 |
| Low-end hardware | phi3:3b, gemma:2b, qwen2:1.5b |

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Out of memory" | Use smaller model or higher quantization (q4 → q3) |
| Very slow (5+ sec/token) | Enable GPU layers, use smaller model |
| Model won't load | Check file path, ensure .gguf format |
| Gibberish output | Wrong prompt format, try chat template |
| Port already in use | Kill existing ollama serve process |

## Next Steps

1. Install Ollama and run `ollama run llama3.2`
2. Try the same prompts you use with cloud models
3. Explore [Local-LLM Prompting](../cheatsheets/local-llm-prompting.md) for optimization tips
4. Check [Hardware Requirements](../local-llm-starter-packs/hardware-requirements.md) for upgrade planning

---

*Running local models is a learning curve. Start simple, then explore. The community at r/LocalLLaMA is very helpful.*