# Getting Started with AI Prompting

A beginner-friendly guide to writing effective prompts for AI tools like ChatGPT, Claude, and local models.

## What Is Prompting?

A **prompt** is the text you send to an AI model to get a response. Think of it like giving instructions to a very knowledgeable but literal-minded assistant.

## Your First Prompt

Try this in any AI chat:

> Write a haiku about learning to code.

Notice how the AI follows the structure (5-7-5 syllables) and topic. That's because your prompt contained clear constraints.

## Core Principles

### 1. Be Specific
Vague prompts get vague answers.

| Vague | Specific |
|-------|----------|
| "Write about nursing" | "Write a 200-word article for new nurses about time management during 12-hour shifts" |
| "Help me code" | "Write a Python function that reads a CSV and returns the average of the 'score' column" |

### 2. Provide Context
The AI doesn't know your situation unless you tell it.

> I'm a nurse transitioning to health informatics. Explain FHIR resources like you're teaching a colleague over coffee.

### 3. Specify Format
Tell the AI exactly how you want the output.

> Return a JSON array of objects with keys: name, specialty, years_experience. No markdown.

### 4. Iterate
First answer is rarely perfect. Refine:

> Make it shorter. Add an example. Change the tone to be more encouraging.

## Practice Exercises

### Exercise 1: The Explainer
Pick a concept you know well. Ask:
> Explain [CONCEPT] to a 12-year-old in 3 sentences.

### Exercise 2: The Formatter
> Take this messy list and return a clean markdown table with columns: Name, Role, Email.
> [PASTE MESSY DATA]

### Exercise 3: The Debugger
> This Python code has a bug. Find it and fix it:
> [PASTE CODE]

## Building a Prompt Workflow

1. **Identify the task** — What exactly do you need?
2. **Write the prompt** — Use the template on the next page
3. **Test** — Run it
4. **Refine** — Adjust based on output
5. **Save** — Keep good prompts for reuse

## Prompt Template

Copy this and fill in:

```
You are a [ROLE] helping [AUDIENCE] with [TASK].

Context: [BACKGROUND]
Constraints: [LIMITS - word count, format, tone]
Output format: [STRUCTURE - JSON, markdown, plain text, etc.]

Task: [SPECIFIC REQUEST]
```

## Common Beginner Mistakes

| Mistake | Why It Hurts | Fix |
|---------|--------------|-----|
| "Write a blog post" | No topic, audience, or length | "Write 800 words for nurses on shift handoff tips" |
| "Fix my code" | No error, context, or goal | "This throws KeyError on line 5. Input dict may lack 'id'. Fix it." |
| One long prompt for everything | Model loses track | Break into separate prompts per task |
| Expecting perfect first try | Iteration is normal | Plan for 2-3 refinements |

## Next Steps

1. **Practice daily** — 10 minutes with real tasks
2. **Save good prompts** — Build your personal library
3. **Read the cheatsheets** — [Prompt Engineering Basics](../cheatsheets/prompt-engineering-basics.md)
4. **Try local models** — [Local LLM Setup](../guides/local-llm-setup.md)

## Resources for Practice

- [OpenAI Playground](https://platform.openai.com/playground) — Free tier available
- [Claude.ai](https://claude.ai) — Free tier available
- [Ollama](https://ollama.com) — Run models locally for free
- [Prompt Engineering Guide](https://promptingguide.ai) — Community resource

---

*Remember: Prompting is a skill. You'll improve with practice, just like learning to chart or code.*