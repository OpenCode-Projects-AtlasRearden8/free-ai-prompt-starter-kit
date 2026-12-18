# Prompt Engineering Basics

Quick reference for core prompting patterns. Use this as your daily cheat sheet.

## Core Patterns

### 1. Role Prompting
Assign a specific persona to guide tone, expertise, and perspective.

```
You are a senior Python developer who writes clean, tested code.
Write a function that parses JSON and handles missing keys gracefully.
```

### 2. Context Framing
Provide background so the model understands the situation.

```
I'm building a CLI tool for nurses to track medication schedules.
The users are non-technical. Explain the data structure simply.
```

### 3. Output Formatting
Specify exactly how you want the response structured.

```
Return a JSON object with these keys:
- "function_name": string
- "parameters": array of {name, type, description}
- "returns": {type, description}
No markdown, no explanation.
```

### 4. Constraint Setting
Define boundaries to keep output focused.

```
Write a 150-word summary. Use only plain English.
No jargon. No bullet points. One paragraph.
```

### 5. Step-by-Step Instructions
Break complex tasks into ordered steps.

```
1. Read the user's request
2. Identify the core problem
3. Propose 2-3 solutions with tradeoffs
4. Recommend one with reasoning
5. Provide implementation outline
```

## Anti-Patterns to Avoid

| Anti-Pattern | Problem | Fix |
|--------------|---------|-----|
| "Write me a blog post" | Too vague | "Write a 800-word blog post for nurses about AI in healthcare, friendly tone, include 3 practical examples" |
| "Fix this code" | No context | "This Python function throws KeyError on line 12. Input is a dict that may lack 'patient_id'. Fix it." |
| "Make it better" | Undefined goal | "Refactor this to use type hints, add docstrings, and reduce cyclomatic complexity below 10" |
| "Act as an expert" | No expertise defined | "Act as a cardiologist with 20 years experience explaining AFib to a new patient" |

## Quick Template

```
You are a [ROLE] helping [AUDIENCE] with [TASK].

Context: [BACKGROUND]
Constraints: [LIMITS]
Output format: [STRUCTURE]
Examples: [IF NEEDED]

Task: [SPECIFIC REQUEST]
```

## Pro Tips

- **Iterate**: First draft is rarely perfect. Refine with follow-up prompts.
- **Separate concerns**: One prompt per distinct task.
- **Use delimiters**: `### INPUT ###` / `### OUTPUT ###` for clarity.
- **Test edge cases**: Ask "What if the input is empty/malformed/huge?"
- **Save good prompts**: Build your personal prompt library.