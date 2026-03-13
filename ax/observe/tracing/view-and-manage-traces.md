---
title: "View & Manage Traces"
source: "https://arize.com/docs/ax/observe/tracing/view-and-manage-traces"
---

After tracing your application, the next step is to look at your data to understand system behavior and identify issues. Because there can be a lot of spans to navigate, it’s helpful to [query traces](/docs/ax/observe/tracing/view-and-manage-traces#query-traces) by specific attributes or narrow results to a [particular time range](/docs/ax/observe/tracing/view-and-manage-traces#time-filters) to focus your investigation. You can also [export trace data](/docs/ax/observe/tracing/view-and-manage-traces#export-traces) for further analysis outside the platform.

# [​](#query-traces) Query Traces

Querying traces allows you to focus your analysis on specific system behaviors. Start by defining your goals, such as identifying performance bottlenecks or isolating spans that contain errors.

## [​](#construct-queries) Construct Queries

To start querying your traces, click on the filter bar. You can **type**, **select**, or **use** [**Alyx**](/docs/ax/alyx/using/search-bar-agent) to help you craft filters that express your question clearly.


Query Syntax Details

## [​](#general-syntax) **General Syntax**

* Format: `"dimension name" = 'value'`
* Enclose the **dimension** in double quotes (`"`) and the **value** in single quotes (`'`).

## [​](#examples) **Examples:**

* **Equals:** `"dimension_name" = 'value'`
* **Not Equals:** `"dimension_name" != 'value'`
* **Contains:** `"dimension_name" contains 'substring'`
* **Null:** `"attributes.input.value" = null` or `"attributes.input.value" is null`
* **IN:** `"dimension_name" IN ('value_1', 'value_2')`
* **AND/OR Support:** Combine multiple conditions using `AND` or `OR`.

## [​](#operators) **Operators:**

* `=` : Equals
* `!=` : Not equals
* `<` : Less than
* `>` : Greater than
* `IN` : Includes

## [​](#functions) Functions:

* **Contains:** Use `contains` to check if a string column contains a substring

✨ You can use [AI Search](/docs/ax/alyx/using/search-bar-agent) to **automatically generate query filters**!Example\*\*:\*\* *“Filter for LLM spans”*

## [​](#multi-span-filters) Multi-Span Filters

For advanced filtering, you can create multiple span queries and define relationships between them. This is useful when you need to find traces based on complex patterns, such as traces where an LLM call follows a retrieval operation, or traces that contain certain spans but exclude others.

To use multi-span filters:

1. Define your first **Span Query** using the standard query syntax
2. Click **Add Span Query** to create additional queries (up to 5 total)
3. Each query is labeled automatically (A, B, C, D, E)
4. Use the **Find Traces Matching** field to define relationships using operators

Multi-Span Filter Operators

## [​](#operators) **Operators**

Combine span queries using these operators:

* **`AND`** - Traces containing at least one span matching A **and** one matching B
  + Example: `A AND B` finds traces with both LLM calls and errors
* **`OR`** - Traces containing at least one span matching A **or** one matching B
  + Example: `A OR B` finds traces using either OpenAI or Anthropic
* **`NOT`** - Traces that do **not** contain spans matching the query
  + Example: `NOT A` finds traces without errors
* **`->`** (Indirectly Calls) - Spans matching A start **before** spans matching B (temporal ordering)
  + Example: `A -> B` finds traces where retrieval happens before LLM generation
* **`=>`** (Directly Calls) - Spans matching A are the **direct parent** of spans matching B (hierarchical relationship)
  + Example: `A => B` finds traces where an agent directly calls a tool

## [​](#complex-queries) **Complex Queries**

You can combine operators with parentheses for sophisticated filtering logic:

* `(A AND B) OR C` - Traces where (A and B both occur) or (C occurs)
* `A AND NOT(B -> C)` - Traces containing A but without the pattern where B precedes C
* `(A => B) AND (B -> C)` - Traces where A directly calls B, and B starts before C

To save your filter and table setup (columns, sort, time range) as a reusable view, see [Saved Views (Tracing)](/docs/ax/observe/tracing/saved-views).

# [​](#time-filters) Time Filters

Time filters let you focus analysis on the period that matters. The **Time Selector** makes it quick to define that window. Choose from presets, use the calendar picker, or type a custom range directly.

* **Typing Custom Range**: You can define exact time windows by typing directly into the selector. Supported formats:
  + **Dates:** `4/1` or `2025-04-01`
  + **Date and time:** `4/1 3:00 AM` or `2025-04-01 15:00`
  + **Ranges:** `4/1 - 4/6` or `4/1 3:00 AM - 4/6 5:00 PM`

* **Relative Time Shortcut**s: For rolling time windows, use shorthand notation in the selector.
  + `15m`, `15min`, `15minutes` → last 15 minutes
  + `1 h`, `1 hr`, `1 hour`, `1 hours` → last hour
  + `10d`, `10day`, `10days` → last 10 days
* **Time Zone Support**: You can set your preferred timezone, and the selection persists across sessions to ensure data is always shown in your local context.

---

# [​](#export-traces) Export Traces

It can be helpful to export the trace data from Arize for a variety of reasons. Common use cases include:

* Testing out evaluations with a subset of the data
* [Create a dataset](/docs/ax/develop/datasets/how-to-datasets) of few-shot examples programmatically
* Augment trace data with metadata programmatically
* Fine-tune a smaller model with production traces from Arize

Arize AX supports [Exporting to a notebook](/docs/ax/observe/tracing/view-and-manage-traces#export-to-notebook) and [Exporting to a CSV](/docs/ax/observe/tracing/view-and-manage-traces#export-to-csv) from the UI:

* Export to Notebook
* Export as CSV

## [​](#export-to-notebook) Export to Notebook

You can export data into code from the Tracing page by selecting **Export to Notebook** from the export dropdown menu. You will be provided with a prefilled function to export your trace data to a dataframe.

Python SDK v8

Python SDK v7


```shiki
from datetime import datetime
from arize import ArizeClient

client = ArizeClient(api_key="your-arize-api-key")

print('#### Exporting your primary dataset into a dataframe.')

primary_df = client.spans.export_to_df(
    space_id='your-arize-space-id',
    project_name='your-arize-project-name',
    start_time='',
    end_time='',
)
```

## [​](#export-as-csv) Export as CSV

You can download data directly as a CSV file from the Tracing page by selecting **Export as CSV** from the export dropdown menu. Please note that the CSV export is designed to capture only a sample of the data, specifically the top 10,000 rows currently displayed on the page.Before exporting, users can customize the output by selecting their desired columns using the table column selector.