# Data Analysis Templates

Prompt templates for AI-assisted data analysis with SQL, Python, and spreadsheets.

## 1. SQL Query Template

```
Write a SQL query to [DO WHAT] using [TABLE/SCHEMA].

Tables:
- [table_name]: columns: [col1: type, col2: type, ...]
- [table_name]: columns: [col1: type, col2: type, ...]

Goal: [DESIRED RESULT]

Requirements:
- Use explicit column names (never SELECT *)
- Filter NULLs appropriately: IS NOT NULL / IS NULL
- Add comments for complex joins
- Compatible with: [DATABASE - PostgreSQL/SQLite/MySQL]
- Order results: [SORT ORDER]

Example output:
SELECT id, name, COUNT(*) as total
FROM orders
WHERE status = 'active'
GROUP BY id, name
ORDER BY total DESC
LIMIT 50;
```

## 2. Python Data Analysis Template

```
Analyze this dataset to [DO WHAT] using Python/pandas.

Input format: [CSV/Excel/Database] with these columns: [COLUMN LIST]
Expected output: [WHAT YOU WANT - e.g., chart, summary stats, cleaned data]

Steps:
1. Load data
2. Clean/missing values: [SPECIFY - fillna strategy, drop rows, etc.]
3. Transform data: [CALCULATIONS, GROUP BY, etc.]
4. Output/visualize: [PLOT/SUMMARY/EXPORT]

Constraints:
- Use pandas only (no spark/heavy libs unless specified)
- Handle edge cases: empty dataframe, all-null columns
- Include brief commentary on findings
```

## 3. Excel/Sheets Formula Template

```
Create an Excel/Sheets formula that [DOES WHAT].

Data layout: [COLUMNS AND THEIR CONTENT]

Formula requirements:
- Handle blank cells gracefully
- Use named ranges if applicable
- Calculate: [WHAT - sum, average, count, etc.]
- Error handling: IFERROR, IFBLANK patterns

Example: `=IF(A2="", "", VLOOKUP(A2, reference, column, FALSE))`
```

## 4. Data Cleaning Template

```
Clean this dataset to prepare for analysis.

Data issues to fix:
- Remove rows where [COLUMN] is blank
- Standardize [COLUMN] values to [FORMAT - e.g., title case, uppercase]
- Convert [COLUMN] from text to [TYPE - e.g., date, number]
- Remove duplicates based on [COLUMN]

Output: Cleaned dataset with same structure, valid values only
```

## 5. Visualization Template

```
Create a data visualization showing [WHAT].

Data: [DESCRIPTION or DATA POINTS]
Chart type: [BAR/LINE/PIE/SCATTER/MAP]

Requirements:
- Clear axis labels and title
- Color scheme: [SPECIFY or use accessible defaults]
- Show: [WHAT PATTERNS/TRENDS TO HIGHLIGHT]
- Format for: [PRESENTATION/REPORT/WEB]

Optional: Add interactivity notes if for web/dashboard
```