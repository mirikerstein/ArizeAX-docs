---
title: "Patterns across traces"
source: "https://arize.com/docs/ax/alyx/arize-copilot/traces-page-agent"
---

Looking through all your traces for issues is cumbersome—like finding a needle in a haystack. Alyx can look over your data fast, find patterns, surface them, and help you apply what matters so insights aren’t ephemeral. Error analysis usually means reading free text, turning it into labels, then figuring out the critical issue—that’s difficult. On the **Traces** page, Alyx is your best friend, with context of your time range and skills for analysis, search, categorization, evals, and more.

## [​](#where-to-find-alyx) Where to find Alyx

Open the Alyx chat from the **Traces** page (the main traces table view). Alyx has context of your current time range and can analyze all traces in that window.

## [​](#key-skills) Key skills

| Skill | Description |
| --- | --- |
| **Traces table preview** | Preview trace data for the selected time range and filter |
| **Aggregate / group by** | Compute count, sum, avg; group by dimension and summarize |
| **Extract categories** | Identify recurring categories in trace data |
| **Assign categories** | Apply category labels to traces |
| **Search** | Build filters or find spans via natural language |
| **Build eval** | Write a custom eval; optimize or align evals |
| **Annotations** | Create configs and annotate multiple spans |
| **Create dataset from spans** | Build a dataset from filtered trace spans; append spans or synthetic data |

*…and more. Alyx can run online tasks and configure task params.*

## [​](#example-prompts) Example prompts

* “What are the most common error types in the last 24 hours?”
* “Group traces by model and show average latency”
* “Extract categories from traces with errors”
* “Create a dataset from traces with hallucinations”
* “Summarize the top issues in my traces”
* “From my annotations, find the critical issue and build an eval for it”