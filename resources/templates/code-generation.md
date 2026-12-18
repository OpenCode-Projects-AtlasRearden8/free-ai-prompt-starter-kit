# Code Generation Templates

Ready-to-use prompt templates for generating code with AI.

## 1. Function Template

```
Write a [LANGUAGE] function that [DOES WHAT].

Function signature: [SIGNATURE]
Inputs: [DESCRIPTION]
Outputs: [DESCRIPTION]
Error handling: [HOW TO HANDLE ERRORS]
Style: [STYLE GUIDELINES]

Examples:
Input: [EXAMPLE] → Output: [EXAMPLE]

Constraints:
- No external libraries unless necessary
- Include type hints/docstrings
- Handle edge cases: empty input, null values, invalid types
```

## 2. Class Template

```
Design a [LANGUAGE] class called [CLASS NAME] that [PURPOSE].

Attributes:
- [attr1]: [type] - [description]
- [attr2]: [type] - [description]

Methods:
- [method1](): [description]
- [method2](): [description]

Requirements:
- Follow [LANGUAGE] naming conventions
- Include docstrings for all methods
- Add basic input validation
- No external dependencies
```

## 3. API Endpoint Template

```
Create a [FRAMEWORK] API endpoint that [DOES WHAT].

Method: [GET/POST/PUT/DELETE]
Path: [ENDPOINT PATH]
Request body: [DESCRIPTION]
Response: [DESCRIPTION]
Status codes: 200, 400, 404, 500

Include:
- Input validation
- Error handling
- Basic authentication check (if applicable)
- Comments explaining each section
```

## 4. Test Template

```
Write unit tests for the following [LANGUAGE] code:

[CODE TO TEST]

Requirements:
- Use [TESTING FRAMEWORK]
- Test happy path
- Test edge cases: empty input, null, invalid types
- Test error handling
- Mock external dependencies
- Aim for 80%+ coverage on this function
```

## 5. Refactoring Template

```
Refactor this [LANGUAGE] code to [GOAL - e.g., improve readability, reduce complexity, add type hints]:

[CODE]

Requirements:
- Preserve existing behavior
- Add docstrings/comments
- Reduce cyclomatic complexity
- Follow [LANGUAGE] best practices
- No breaking changes to public API
```

## 6. SQL Query Template

```
Write a SQL query that [DOES WHAT].

Tables:
- [table1]: [columns]
- [table2]: [columns]

Requirements:
- Use explicit column names (no SELECT *)
- Add appropriate indexes suggestions
- Handle NULL values
- Include comments explaining joins/filters
- Compatible with [DATABASE TYPE - e.g., PostgreSQL, SQLite]
```

## 7. Bash/CLI Script Template

```
Write a [bash/powershell] script that [DOES WHAT].

Requirements:
- Check for required dependencies at start
- Handle errors gracefully (set -e, trap)
- Accept command-line arguments or flags
- Print helpful usage message
- Include comments explaining each section
- Make executable (chmod +x)
```

## Usage Tips

- **Iterate**: Generate → Test → Refine → Regenerate
- **Specify version**: "Python 3.10+" or "React 18+"
- **Review before running**: Never run AI-generated code without reviewing
- **Test in isolation**: Test generated functions separately before integrating
- **Save what works**: Build your own template library from successful prompts