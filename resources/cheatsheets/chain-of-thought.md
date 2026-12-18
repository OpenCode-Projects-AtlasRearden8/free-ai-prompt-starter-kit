# Chain-of-Thought Prompting

Guide the model through step-by-step reasoning before giving the final answer. Best for math, logic, debugging, and complex decisions.

## Why Chain-of-Thought Works

LLMs predict tokens one at a time. Asking for reasoning steps lets the model "work out" intermediate conclusions before committing to a final answer. This reduces hallucination and improves accuracy on multi-step problems.

## Basic Chain-of-Thought Template

```
Solve this step by step. Show your reasoning before the final answer.

[PROBLEM]

Reasoning:
[STEP 1]
[STEP 2]
[STEP 3]

Final Answer: [YOUR ANSWER]
```

## Example: Medication Dosage Calculation

```
Calculate the correct IV drip rate for 1L saline over 4 hours with a drop factor of 15 gtt/mL.

Reasoning:
Step 1: Convert 4 hours to minutes = 240 minutes.
Step 2: 1000 mL / 240 minutes = 4.17 mL per minute.
Step 3: 4.17 mL/min × 15 gtt/mL = 62.5 gtt/min.
Step 4: Round to nearest whole number for pump settings.

Final Answer: 63 gtt/min (approximately 62.5 gtt/min)
```

## Example: Code Debugging

```
The following Python function throws a KeyError when patient_id is missing from the input dict. Debug it step by step.

def get_patient_name(data):
    return data["patient_id"].name

Reasoning:
Step 1: The error occurs because data["patient_id"] raises KeyError when "patient_id" key doesn't exist.
Step 2: Even if "patient_id" exists, calling .name on it assumes it's an object, not a string/int.
Step 3: Use .get() for safe key access with a default value.
Step 4: Validate the type before accessing .name attribute.

Final Answer:
def get_patient_name(data):
    patient_id = data.get("patient_id")
    if patient_id is None:
        return None
    return getattr(patient_id, "name", str(patient_id))
```

## Chain-of-Thought Variants

| Variant | Best For |
|---------|----------|
| Zero-shot CoT | "Think step by step" appended to prompt |
| Few-shot CoT | Example reasoning chains included |
| Self-consistency | Generate multiple reasoning paths, pick majority answer |
| Least-to-most | Break hard problem into sub-problems, solve each |

## Zero-Shot CoT (Quickest)

Just add this phrase to your prompt:

> Think step by step before answering.

Or:

> Explain your reasoning first, then provide the final answer.

## When NOT to Use CoT

- Simple factual questions ("What is the capital of France?")
- Creative writing where reasoning slows flow
- Tasks with known deterministic answers
- When token budget is tight (reasoning costs tokens)

## Output Control

To prevent the model from revealing internal chain-of-thought (for safety or cleaner output):

```
Provide only the final answer. Do not show reasoning.
```

Or use a two-pass approach: first generate reasoning internally, then summarize.

## Tips

- Ask for "reasoning" before "answer" — order matters
- Number steps explicitly (Step 1, Step 2...)
- For complex problems, break into sub-questions first
- Verify each step independently before accepting final answer