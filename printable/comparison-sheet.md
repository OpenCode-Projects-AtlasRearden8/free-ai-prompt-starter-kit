# Prompt Pattern Comparison Sheet

A printable side-by-side reference of 12 prompting patterns. Print this page (landscape recommended) and keep at your desk.

---

## Quick Reference Table

| Pattern | When to Use | Key Syntax | Best For | Avoid When |
|---------|-------------|------------|----------|------------|
| **Role Prompting** | Need specific expertise/tone | "You are a [ROLE]..." | Consistent voice, domain expertise | Quick one-off tasks |
| **Context Framing** | Model needs background | "Context: [BACKGROUND]" | Complex tasks, domain-specific | Simple Q&A |
| **Output Formatting** | Need structured output | "Return JSON with keys: ..." | API responses, parsing, automation | Creative writing |
| **Constraint Setting** | Boundaries needed | "Under 100 words. No jargon." | Compliance, length limits, tone | Open-ended exploration |
| **Step-by-Step** | Multi-stage reasoning | "1. ... 2. ... 3. ..." | Complex logic, debugging, planning | Simple lookups |
| **Few-Shot** | Pattern consistency | "Example 1: ... Example 2: ..." | Classification, formatting, style | Creative/variable tasks |
| **Chain-of-Thought** | Accuracy over speed | "Think step by step..." | Math, logic, debugging, decisions | Time-critical, simple tasks |
| **Delimiters** | Prevent confusion | "### INPUT ### ... ### OUTPUT ###" | Mixed content, structured data | Short, clear prompts |
| **Self-Consistency** | Critical accuracy | Run 3x, take majority vote | Medical, financial, safety-critical | Low-stakes, high-volume |
| **Least-to-Most** | Hard problems | "Break into sub-problems..." | Complex reasoning, multi-hop | Simple tasks |
| **Negative Constraints** | Prevent bad outputs | "Do not use jargon. No markdown." | Safety, compliance, formatting | Creative generation |
| **Meta-Prompting** | Prompt improvement | "Improve this prompt: ..." | Prompt engineering workflows | Direct task execution |

---

## Decision Flowchart

```
START: What do you need?
├─ Specific expert voice? → ROLE PROMPTING
├─ Exact output format? → OUTPUT FORMATTING + DELIMITERS
├─ Consistent pattern? → FEW-SHOT
├─ Complex reasoning? → CHAIN-OF-THOUGHT or LEAST-TO-MOST
├─ Need boundaries? → CONSTRAINTS + NEGATIVE CONSTRAINTS
├─ Multi-step task? → STEP-BY-STEP
├─ Critical accuracy? → SELF-CONSISTENCY
└─ Improving prompts? → META-PROMPTING
```

---

## Pattern Combos (Power Moves)

| Combo | Use Case |
|-------|----------|
| Role + Context + Format | "You are a nurse educator. Context: teaching new grads. Return 3 bullet points." |
| Few-Shot + Delimiters | Classification with clean separation |
| Chain-of-Thought + Constraints | "Think step by step. Under 200 words. Final answer only." |
| Role + Negative Constraints | "You are a patient advocate. Do not use medical jargon. Plain English only." |
| Step-by-Step + Self-Consistency | Critical calculation, run 3 times, verify agreement |

---

## Quality Checklist (Before Sending)

- [ ] Role defined?
- [ ] Context provided?
- [ ] Output format specified?
- [ ] Constraints stated?
- [ ] Examples included (if pattern needs)?
- [ ] Delimiters used (if mixed content)?
- [ ] Negative constraints for safety?
- [ ] Tested on edge case?

---

## Print Tips

- **Paper**: Letter or A4, landscape orientation
- **Font**: 9-10pt for table, 11pt for headers
- **Margins**: 0.5" all sides
- **Color**: Print in color for best readability (difficulty badges)
- **Laminate**: For desk reference durability

---

*Generated from Free AI Prompt Starter Kit — free, offline, no tracking.*