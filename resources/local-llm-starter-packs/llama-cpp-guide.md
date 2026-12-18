# Llama CPP Guide

Run Llama models with maximum control — GGUF format, CPU/GPU flexible.

## What is llama.cpp?

A C/C++ implementation running LLM inference with GGUF quantized models. Supports:
- CPU inference (SSE/AVX/NEON)
- GPU via Vulkan, Metal, OpenGL
- Server mode
- Python bindings

## Download GGUF Models

GGUF is the new model format that replaced GGML. All modern local models use it.

### From Hugging Face (direct download)

```bash
# 7B parameter model, medium quality
wget https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF/resolve/main/llama-2-7b-chat.Q4_K_M.gguf

# 13B parameter model
wget https://huggingface.co/TheBloke/Llama-2-13B-Chat-GGUF/resolve/main/llama-2-13b-chat.Q4_K_M.gguf

# Smaller model for low-RAM systems
wget https://huggingface.co/TheBloke/Mistral-7B-Chat-GGUF/resolve/main/mistral-7b-chat.Q4_K_M.gguf
```

Model naming convention: `NAME.Q{quality}_K_{size}.gguf`
- Quality: Q2, Q3, Q4, Q5, Q8 (higher = better quality, larger file)
- Size: S, M, L (file size multiplier)

### GGUF Quality Scale (7B model)

| Quant | File Size | RAM Needed | Quality | Speed |
|-------|-----------|------------|---------|-------|
| q2_K | ~1.4 GB | 2 GB | Lower | Fastest |
| q3_K_M | ~2.4 GB | 3 GB | Good | Fast |
| q4_K_M | ~3.5 GB | 4 GB | Very good | Fast |
| q5_K_M | ~5.0 GB | 5 GB | Excellent | Medium |
| q8_0 | ~7.0 GB | 8 GB | Near original | Slow |

## Run Models with llama.cpp Binary

### Basic Run

```bash
# Interactive chat
./main -m llama-2-7b-chat.Q4_K_M.gguf -p "Hello!"

# Non-interactive
./main -m llama-2-7b-chat.Q4_K_M.gguf -p "Write a Python function" -n 100
```

### Common Options

```bash
# Context window (tokens)
./main -m model.gguf -c 2048

# GPU offload (Vulkan/Metal/OpenGL)
./main -m model.gguf --gpu-layers 35   # Offload 35 layers to GPU

# Server mode
./main -m model.gguf --host 0.0.0.0 --port 8080

# Memory optimization
./main -m model.gguf -ngl 0         # No GPU layers (CPU only)
```

### Python API

```python
from llama_cpp import Llama

llm = Llama(
    model_path="llama-2-7b-chat.Q4_K_M.gguf",
    n_ctx=2048,
    n_gpu_layers=-1,  # -1 = auto, 0 = CPU only
    verbose=True
)

output = llm(
    "Write a function to calculate factorial",
    max_tokens=50,
    stop=["\n\n"],
    echo=False
)

print(output['choices'][0]['text'])
```

## GPU Acceleration Options

| Platform | Method | Command |
|----------|--------|---------|
| **NVIDIA GPU** | CUDA/Vulkan | `--gpu-layers 35 -b 512` |
| **AMD GPU** | Vulkan | `--gpu-layers 35` |
| **Apple Silicon** | Metal | `--gpu-layers 35 -b 512` |
| **No GPU** | CPU only | `--gpu-layers 0` |

*Check `./main --help` for all options.*

## Quantization Comparison

Same model, different quant levels:

```bash
# Compare q4 vs q5 on same prompt
./main -m llama-2-7b-chat.q4_K_M.gguf -p "Write code" -n 50
./main -m llama-2-7b-chat.q5_K_M.gguf -p "Write code" -n 50
```

**Rule of thumb**: Start with q4_K_M. Only go higher if you need better quality and have RAM.

## Server Mode (OpenAI-Compatible)

```bash
./llama.cpp/server -m llama-2-7b-chat.Q4_K_M.gguf \
  --host 0.0.0.0 \
  --port 8080 \
  --n-gpu-layers 35 \
  --context-size 2048
```

Then use with Python:
```python
import openai
client = openai.OpenAI(base_url="http://localhost:8080/v1", api_key="dummy")
```

## Troubleshooting

| Problem | Fix |
|---------|-------|
| `Error: failed to load model` | Check file path, ensure .gguf format |
| `CUDA out of memory` | Reduce `--gpu-layers`, use smaller quant |
| Slow output (CPU only) | Use q2 or q3 quant, or enable GPU |
| Context window too small | Increase `-c` / `n_ctx` |
| Gibberish output | Wrong tokenizer, verify model file integrity |

## Performance Tips

1. **Match quant to hardware**: 8GB RAM → q4_K_M, 4GB → q3_K_M
2. **Start with GPU layers = 25** if unsure
3. **Use `--log-level verbose`** first run to see model info
4. **Benchmark with `./main -b benchmark`** (builtin benchmark)
5. **Keep model and context in RAM**: don't run huge models on swap

## Quick Start Commands

```bash
# Build (first time only)
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
make

# Download model
wget https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF/resolve/main/llama-2-7b-chat.Q4_K_M.gguf

# Run
./main -m llama-2-7b-chat.Q4_K_M.gguf

# Run with GPU (NVIDIA)
./main -m llama-2-7b-chat.Q4_K_M.gguf --gpu-layers 35

# Server mode
./llama.cpp/server -m llama-2-7b-chat.Q4_K_M.gguf --port 8080
```

---

*Llama.cpp gives you maximum control. Start with Ollama for ease, then move to llama.cpp when you need fine-grained tuning.*