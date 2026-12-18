# Few-Shot Prompting

Using examples to teach the model what you want. One of the most effective techniques for consistent output.

## When to Use Few-Shot

- Consistent formatting required
- Specific style or tone needed
- Complex reasoning patterns
- Domain-specific terminology
- Few-shot > zero-shot for most tasks

## Example Count Guidelines

| Task Complexity | Recommended Shots |
|-----------------|-------------------|
| Simple classification | 2-3 |
| Formatting / structure | 3-5 |
| Reasoning / multi-step | 5-8 |
| Creative / style matching | 3-10 |

**More is not always better.** After ~8 examples, returns diminish and context fills up.

## Formatting Examples

### With Delimiters (Recommended)

```
Classify the sentiment as POSITIVE, NEGATIVE, or NEUTRAL.

Example 1:
Input: "The new scheduling system saves me 2 hours per shift."
Output: POSITIVE

Example 2:
Input: "Patient loads are unsafe and management ignores us."
Output: NEGATIVE

Example 3:
Input: "The cafeteria changed the menu on Tuesdays."
Output: NEUTRAL

Now classify:
Input: "Charting takes too long but the new templates help."
Output:
```

### JSON Format (For Structured Output)

```
Extract medication name, dose, and frequency. Return JSON.

Examples:
{"text": "Take 500mg amoxicillin three times daily", "output": {"medication": "amoxicillin", "dose": "500mg", "frequency": "three times daily"}}
{"text": "Lisinopril 10mg once daily", "output": {"medication": "lisinopril", "dose": "10mg", "frequency": "once daily"}}

Input: "Metformin 500mg twice daily with meals"
Output:
```

## Key Principles

1. **Diverse examples** — Cover edge cases, variations, not just happy path
2. **Consistent format** — Same input/output structure every time
3. **Representative** — Examples should match real input distribution
4. **Order matters** — Put hardest/closest examples last (recency bias)

## Common Mistakes

| Mistake | Result |
|---------|--------|
| All positive examples | Model never outputs negative |
| Too similar examples | Overfitting, poor generalization |
| No delimiter separation | Model confuses example boundaries |
| Examples too long | Context window exhausted |

## Zero-Shot vs Few-Shot Decision

```
Use ZERO-SHOT when:
- Task is simple (summarization, translation)
- No examples available
- Need broad, creative responses

Use FEW-SHOT when:
- Output must follow exact format
- Domain-specific patterns exist
- Consistency matters more than creativity
```

## Mini-Template

```
Task: [WHAT YOU WANT]

Examples:
[EXAMPLE 1 - typical case]
[EXAMPLE 2 - variation]
[EXAMPLE 3 - edge case]

Input: [YOUR ACTUAL INPUT]
Output:
```