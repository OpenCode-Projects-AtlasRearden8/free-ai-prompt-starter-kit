# Local-LLM Prompting

Optimizing prompts for smaller local models (7B-70B parameters) running on personal hardware via Ollama, llama.cpp, LM Studio, etc.

## Differences from Cloud Models

| Factor | Cloud Models (GPT-4, Claude) | Local Models (Llama, Qwen, etc.) |
|--------|------------------------------|----------------------------------|
| Context window | 128K+ tokens | 4K-32K tokens typical |
| Instruction following | Strong | Variable, often weaker |
| Reasoning depth | Strong | Needs more explicit structure |
| Token budget | Expensive | Free, but slower |
| Privacy | Data leaves your device | Stays local |

## Prompt Adjustments for Local Models

### 1. Be More Explicit
Local models need clearer instructions.

```
❌ Too vague:
Summarize this.

✅ Better:
Summarize the following text in 3 bullet points. Each bullet under 20 words.
```

### 2. Use Structured Delimiters
Local models benefit from clear section boundaries.

```
### SYSTEM ###
You are a helpful assistant who answers concisely.

### USER ###
What is the capital of France?

### ASSISTANT ###
```

### 3. Avoid Complex Reasoning Chains
Smaller models struggle with deep chain-of-thought. Break tasks into smaller prompts instead.

### 4. Watch Token Budget
Long prompts consume context quickly. Be concise.

```
❌ Long:
Please read the following entire medical chart and summarize everything including patient history, medications, allergies, lab results, and provider notes in detail...

✅ Concise:
Summarize key medications and allergies from this chart excerpt:
[CHART]
```

## Format-Specific Tips

### JSON Output

Local models often struggle with strict JSON. Add explicit formatting and consider regex post-processing.

```
Return ONLY valid JSON. No markdown code blocks. No explanation.
Keys: medication, dose, frequency
```

### Code Generation

Specify language and avoid requiring imports the model might not know.

```
Write a Python function to calculate BMI. No imports needed.
```

## Model-Specific Notes

### Ollama
- Uses system prompt via `--system` flag or in conversation
- Good at following simple system instructions
- Works best with conversational format

### llama.cpp
- Minimal instruction following by default
- May need few-shot examples in prompt
- Works well with GGUF quantized models

### LM Studio
- Chat interface handles system prompts
- Supports various local model formats

## Recommended Prompt Structure

```
[SYSTEM]
You are [ROLE]. [BEHAVIOR GUIDELINES].

[FEW-SHOT EXAMPLES - optional]
Example input: ...
Example output: ...

[USER]
[TASK INPUT]

[ASSISTANT]
```

## Sample Prompts by Task

### Classification
```
Classify the patient message as: URGENT, ROUTINE, or ADMINISTRATIVE.
Return only the category word.

Message: "I have chest pain and shortness of breath"
Category:
```

### Summarization
```
Summarize in 2 sentences for a nurse handoff. Include patient name, main concern, and action items.
```

### Data Extraction
```
Extract: medication name, dosage, frequency. Return as comma-separated values.
Text: "Take lisinopril 10mg once daily in the morning."
Output:
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Model ignores instructions | Add more explicit constraints, reduce prompt length |
| Repeated loops | Lower temperature, add stop sequences |
| Truncated output | Reduce input size, increase max_tokens |
| Wrong format | Add few-shot examples, use delimiters |
| Hallucinations | Ask model to say "I don't know" when unsure |

## Quick Start

1. Install Ollama: `ollama run llama3.2`
2. Try a basic prompt: "Explain AI like I'm 5"
3. Gradually add structure: roles, delimiters, examples
4. Track what works in your personal prompt library