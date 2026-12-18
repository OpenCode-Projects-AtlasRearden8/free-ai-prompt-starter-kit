# Prompt Optimization

Iterative techniques for improving AI prompts through measurement and feedback.

## The Optimization Loop

```
1. Baseline → 2. Test → 3. Measure → 4. Refine → 5. Repeat
```

### Step 1: Establish Baseline
Record your current prompt and sample outputs. Save them:
- Prompt text
- Input example
- Model output
- Your quality rating (1-5)

### Step 2: Create Test Cases
Build a small test set (5-10 inputs). Include:
- Typical cases
- Edge cases (empty input, special characters)
- Expected behavior notes

### Step 3: Measure Quality
Rate outputs on:
- Accuracy (factually correct?)
- Format (matches structure?)
- Completeness (all parts addressed?)
- Tone (appropriate for audience?)

Use a simple spreadsheet:

| Input | Prompt Version | Output | Accuracy | Format | Complete | Notes |
|-------|---------------|--------|----------|--------|----------|-------|

### Step 4: Refine
Change one thing at a time:
- Add more context
- Change wording
- Add examples
- Restructure output format

### Step 5: Compare
Run old vs. new prompt on same test cases. Compare scores.

## Common Optimization Techniques

### Add Examples (Few-Shot)
```
Before: "Classify this email as spam or not spam."
After:  Add 5 labeled examples → accuracy improves dramatically.
```

### Use Delimiters
```
Before: "Summarize this text."
After:  "Summarize ### TEXT ### into 3 bullets."
```

### Chain-of-Thought
```
Before: "What is the total dosage?"
After:  "Calculate step by step, then give the total."
```

### Negative Constraints
```
Before: "Write a summary."
After:  "Write a summary. Do not use jargon. Under 100 words."
```

### Role Assignment
```
Before: "Explain this lab result."
After:  "You are a lab technician explaining results to a patient with no medical background."
```

## A/B Testing Prompts

```
Test A (Current):
"Summarize this patient note."

Test B (Optimized):
"You are a medical scribe. Summarize the following patient note into: Chief Complaint, History of Present Illness, Assessment, Plan. Use plain language. Under 150 words."
```

Run both on 10 identical notes. Score each. Pick winner. Iterate further from winner.

## Version Control for Prompts

Save prompts like code:

```
prompts/
├── v1_summarize_patient_note.txt
├── v2_summarize_patient_note_with_format.txt
├── v3_summarize_patient_note_with_examples.txt
└── README.md
```

Include date, changes made, and test results in each file.

## Anti-Patterns in Optimization

| Anti-Pattern | Why | Better Approach |
|--------------|-----|-----------------|
| Changing everything at once | Can't tell what helped | One change per iteration |
| Testing on one example | Not representative | 5-10 diverse test cases |
| Only checking "sounds good" | Misses accuracy | Verify facts independently |
| Forgetting to save versions | Can't roll back | Save every iteration |

## Quick Checklist Before Declaring a Prompt "Done"

- [ ] Tested on 5+ diverse inputs
- [ ] Edge cases handled (empty, null, special chars)
- [ ] Output format verified consistently
- [ ] Another person reviewed output
- [ ] Prompt saved with version and date
- [ ] Test results documented

---

*Prompt optimization is a skill that compounds. A 10% better prompt used daily saves hours over a year.*