# Evaluating LLM Outputs

How to judge AI-generated content for accuracy, reliability, and usefulness — especially important in healthcare and technical contexts.

## Why Evaluation Matters

LLMs can:
- **Hallucinate** facts confidently
- **Miss edge cases** in code
- **Use outdated information** (training cutoff)
- **Lose context** in long conversations

You must verify before using output — especially for clinical decisions, production code, or patient-facing content.

## Evaluation Framework

### 1. Accuracy
Check facts against trusted sources.

| Check | How |
|-------|-----|
| Medical facts | Compare against clinical guidelines, UpToDate, peer-reviewed sources |
| Code syntax | Run in interpreter, check for errors |
| APIs/libraries | Check official documentation |
| Dates/numbers | Verify against primary sources |

### 2. Completeness
Does the output address all parts of the request?

| Check | Question |
|-------|----------|
| All requirements | Did I ask for 3 things? Did I get 3 things? |
| Edge cases | Did the model handle empty input, errors, invalid types? |
| Formatting | Is JSON valid? Is markdown rendered correctly? |

### 3. Consistency
Run the same prompt twice. Do you get similar results?

- High consistency = reliable for automation
- Low consistency = needs more constraints

### 4. Tone & Appropriateness
Is the output suitable for the audience?

| Audience | Appropriate Tone |
|----------|-----------------|
| Patients | Plain English, encouraging, no jargon |
| Colleagues | Professional, concise, technical where needed |
| Developers | Code-focused, comments, best practices |

## Red Flags

| Red Flag | Example | Action |
|----------|---------|--------|
| Confident wrong facts | "The FDA approved this drug last week" (when it didn't) | Verify immediately |
| Missing error handling | Code that crashes on null input | Add validation |
| Generic advice | "Consult your doctor" without specifics | Add actionable details |
| Overly verbose | 500-word answer to yes/no question | Add length constraint |
| Jargon for lay audience | "Titrate the ACE inhibitor" for a patient | Rewrite in plain language |

## Evaluation Scorecard

Rate each output 1-5:

| Criterion | Score | Notes |
|-----------|-------|-------|
| Accuracy | | |
| Completeness | | |
| Format compliance | | |
| Tone appropriate | | |
| No hallucinations | | |

**Acceptable**: Average ≥ 4.0 with no 1s or 2s on safety-critical items.

## Healthcare-Specific Checks (Education Only)

⚠️ **Never use AI output for actual medical decisions without clinician review.**

| Check | Question |
|-------|----------|
| Clinical accuracy | Verified against current guidelines? |
| Dosing safety | Any medication doses mentioned? Verify with pharmacist |
| Contraindications | Did the model miss allergy/interaction warnings? |
| Patient safety | Could incorrect info harm a patient? |
| Disclaimer | Does output state it's educational, not medical advice? |

**Always add**: "This information is for educational purposes only and is not medical advice. Consult a qualified healthcare professional."

## Automated Checks (Where Possible)

```python
# Example: validate JSON output
import json

try:
    data = json.loads(llm_output)
    assert "medication" in data
    assert "dose" in data
except (json.JSONDecodeError, AssertionError):
    print("Output validation failed — retry or manual review")
```

```python
# Example: check for disclaimer in healthcare output
if "educational purposes" not in output.lower():
    print("Missing disclaimer — add before sharing")
```

## Human Review Workflow

1. **Generate** output with AI
2. **Scan** for obvious errors (wrong names, dates, syntax)
3. **Verify** facts against trusted sources
4. **Test** code in safe environment
5. **Review** tone for audience appropriateness
6. **Document** who reviewed and when

## Retry Strategies

When output is poor:
- Add more context
- Provide examples
- Break into smaller prompts
- Ask model to "think step by step"
- Try different model (local vs cloud)

---

*Evaluation isn't about distrusting AI — it's about using it responsibly. Treat AI output like a junior colleague's work: helpful, but always review before signing off.*