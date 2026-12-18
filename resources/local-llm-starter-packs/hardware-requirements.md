# Hardware Requirements

Calculate what hardware you need for running local LLMs at different scales.

## Minimum Viable Setup

| Goal | CPU | RAM | GPU VRAM | Storage | Example Use |
|------|-----|-----|----------|---------|-------------|
| Try local models (3B) | Any modern | 8 GB | 0 GB | 5 GB | Chat, basic Q&A |
| Run Ollama models | 2-core+ | 8 GB | Optional | 10 GB | Experimentation |

## Recommended for Daily Use

| Goal | CPU | RAM | GPU VRAM | Storage | Example Use |
|------|-----|-----|----------|---------|-------------|
| General chat + coding | 4-core+ | 16 GB | 8 GB+ | 20 GB | Daily use, multiple models |
| Serve to others | 6-core+ | 32 GB | 12 GB+ | 50 GB | Small team API |

## Serious / Production Use

| Goal | CPU | RAM | GPU VRAM | Storage | Example Use |
|------|-----|-----|----------|---------|-------------|
| Multiple concurrent users | 8-core+ | 64 GB | 24 GB+ | 100 GB | Shared service, fine-tuning |
| Large model fine-tuning | 16-core+ | 128 GB | 48 GB+ | 200 GB | Custom model development |

## Model Size vs. Hardware Cheat Sheet

### 1B - 3B Parameter Models
- **Examples**: Phi-3:3b, Gemma:2b, Mistral:3b
- **RAM**: 4-8 GB
- **Speed**: Good on CPU alone
- **Best for**: Laptops, tablets, phones, very limited budgets

### 7B Parameter Models
- **Examples**: Llama-2-7b, Mistral-7b, Nemotron
- **RAM**: 8-16 GB (quantized)
- **Speed**: Good on CPU, better with GPU
- **Best for**: Daily driver, code help, writing assistance

### 13B Parameter Models
- **Examples**: Llama-2-13b, Mistral-2-13b
- **RAM**: 16-32 GB (quantized)
- **Speed**: Needs GPU for good speed
- **Best for**: Quality-focused tasks, analysis, summarization

### 30B+ Parameter Models
- **Examples**: Llama-3-30b, Mixtral-8x7b
- **RAM**: 32-64 GB minimum, 64+ GB recommended
- **Speed**: GPU essential
- **Best for**: Research, specialized domains, production

## Quantization Impact on RAM

Same model at different quant levels:

| Model | q2_K RAM | q3_K_M RAM | q4_K_M RAM | q5_K_M RAM | q8_0 RAM |
|-------|----------|------------|------------|------------|----------|
| 7B | 2 GB | 3 GB | 4 GB | 5 GB | 8 GB |
| 13B | 4 GB | 6 GB | 8 GB | 10 GB | 16 GB |
| 30B | 8 GB | 12 GB | 16 GB | 20 GB | 40 GB |

**Rule**: Pick the smallest quant that meets your quality needs. Start with q4_K_M.

## Storage Requirements

Download sizes (7B model examples):

| Quant | File Size | Recommended Free Space |
|-------|-----------|----------------------|
| q2_K | ~1.4 GB | 3 GB |
| q3_K_M | ~2.4 GB | 5 GB |
| q4_K_M | ~3.5 GB | 7 GB |
| q5_K_M | ~5.0 GB | 10 GB |
| q8_0 | ~7.0 GB | 15 GB |

**Tip**: Download 2-3 sizes smaller than you think you need. You can always redownload.

## Apple Silicon (M1/M2/M3) Specifics

| Mac Model | Unified Memory | Best Model | Notes |
|-----------|---------------|------------|-------|
| M1 Air/Pro | 8 GB | Llama-2-7b:q3_K_M | Works, but may swap |
| M1 Pro/Max | 16 GB | Llama-2-7b:q4_K_M | Great performance |
| M1 Ultra | 64 GB | Llama-2-65b or Llama-3-8b | Excellent |
| M2/M3 | 8-32 GB | Llama-2-7b to 30b | Depends on chip |

**Key insight**: Unified memory counts for both CPU and GPU. M1/M3 chips are very efficient at LLM inference.

## Linux Server Considerations

- **GPU**: NVIDIA CUDA best supported. AMD Vulkan works. Apple Silicon via Linux is experimental.
- **Swap**: Do NOT rely on swap for LLM inference. Use physical RAM only.
- **NUMA**: On multi-socket systems, bind processes to correct NUMA nodes for best performance.
- **Docker**: Use `--gpus all` for NVIDIA, or host mount `/dev/kvm` for KVM acceleration.

## Buying Guide (If Starting Fresh)

### Budget Build (~$800)
- CPU: Ryzen 5 7500F or i5-13600K (6 cores, no integrated graphics needed if using GPU)
- RAM: 32 GB DDR5
- Storage: 1 TB NVMe
- GPU: Not needed for CPU-only LLM work

### Balanced Build (~$1,500)
- CPU: Ryzen 7 7700 or i5-13600K
- RAM: 32 GB DDR5
- Storage: 1 TB NVMe + 2 TB HDD for model archive
- GPU: Optional (NVIDIA 3060/4060 VRAM 8GB helps, but CPU works fine)

### Production Build (~$3,000+)
- CPU: Ryzen 9 7950X or Threadripper PRO
- RAM: 64-128 GB DDR5
- Storage: 2+ TB NVMe
- GPU: NVIDIA RTX 4090 (24GB) or RTX A6000

## Quick Decision Matrix

Answer these questions → Pick your tier:

1. **Will you use GPU acceleration?** → Yes → Get NVIDIA GPU with 8GB+ VRAM. No → Focus on RAM and CPU.
2. **How much RAM can you install?** → 16 GB → 7B models. 32 GB → 13B models. 64 GB+ → 30B+ models.
3. **Primary use?** → Personal learning → 7B. Daily driver + code → 7B-13B. Team sharing → 13B+. Production → 30B+.
4. **Portability needed?** → Laptop → Focus on power efficiency + 16-32 GB RAM. Desktop → Max out specs.
5. **Budget ceiling?** → $500 → Used business hardware + 16 GB. $1,500 → New mid-range. $3,000+ → Enthusiast/pro.

## Next Steps

1. Check your current hardware: `free -h` (Linux/macOS) or Task Manager (Windows)
2. Read Ollama Quickstart: [ollama-quickstart.md](../cheatsheets/local-llm-prompting.md) and run a small model
3. Check your model options: browse GGUF models at [huggingface.co](https://huggingface.co)

---

*Hardware is the biggest constraint, but also the biggest one-time investment. Start small, upgrade as needed.*