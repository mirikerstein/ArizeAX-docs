---
title: "Spans"
source: "https://arize.com/docs/api-clients/python/version-8/client-resources/spans"
---

Log, query, and update LLM traces programmatically. Upload bulk traces or update evaluations and annotations after the fact.

## [​](#key-capabilities) Key Capabilities

* List and filter spans for a project
* Bulk upload traces from offline processing
* Update evaluations asynchronously (LLM-as-judge patterns)
* Add human feedback and annotations
* Attach custom metadata for filtering and analysis
* Export spans for offline analysis

## [​](#list-spans) List Spans

`spans.list` is currently in **ALPHA**. A one-time warning is emitted on first use. For downloading large volumes of spans, use `export_to_df` instead.

List spans for a project within an optional time window. Spans are returned in descending start-time order (most recent first). If `start_time` and `end_time` are not provided, the last seven days are queried.


```shiki
from datetime import datetime

resp = client.spans.list(
    project_id="your-project-id",
    start_time=datetime(2024, 1, 1),  # optional
    end_time=datetime(2024, 2, 1),    # optional
    limit=100,
)

for span in resp.spans:
    print(span.span_id, span.name)
```

### [​](#filter-spans) Filter Spans

Use the `filter` parameter to narrow results by status, evaluation labels, annotation labels, or latency:


```shiki
# Filter by status
resp = client.spans.list(
    project_id="your-project-id",
    filter="status_code = 'ERROR'",
)

# Filter by evaluation label
resp = client.spans.list(
    project_id="your-project-id",
    filter="eval.Correctness.label = 'correct'",
)

# Filter by annotation label
resp = client.spans.list(
    project_id="your-project-id",
    filter="annotation.Quality.label = 'good'",
)

# Filter by latency
resp = client.spans.list(
    project_id="your-project-id",
    filter="latency_ms > 1000",
)

# Combine filters with AND / OR
resp = client.spans.list(
    project_id="your-project-id",
    filter="status_code = 'ERROR' AND eval.Correctness.label = 'correct'",
)
```

For details on pagination, field introspection, and data conversion (to dict/JSON/DataFrame), see [Response Objects](/docs/api-clients/python/version-8/overview#response-objects).

## [​](#log-spans) Log Spans

Upload traces in bulk from offline processing or batch evaluation.


```shiki
import pandas as pd

# Prepare spans DataFrame
spans_df = pd.DataFrame([
    {
        "context.span_id": "span-1",
        "context.trace_id": "trace-1",
        "name": "llm_call",
        "span_kind": "LLM",
        "start_time": "2024-01-15T10:00:00Z",
        "end_time": "2024-01-15T10:00:02Z",
        "attributes.llm.model_name": "gpt-4",
        "attributes.llm.input_messages": [...],
        "attributes.llm.output_messages": [...],
    },
])

# Optional: include evaluations
evals_df = pd.DataFrame([
    {
        "context.span_id": "span-1",
        "name": "Correctness",
        "label": "correct",
        "score": 1.0,
    },
])

# Log spans
response = client.spans.log(
    space_id="your-space-id",
    project_name="my-llm-app",
    dataframe=spans_df,
    evals_dataframe=evals_df,  # Optional
)

print(f"Logged spans successfully: {response.status_code}")
```

### [​](#log-spans-only) Log Spans Only


```shiki
client.spans.log(
    space_id="your-space-id",
    project_name="my-llm-app",
    dataframe=spans_df,
)
```

## [​](#update-evaluations) Update Evaluations

Add or update evaluations for existing spans (useful for LLM-as-judge patterns).


```shiki
import pandas as pd

evals_df = pd.DataFrame([
    {
        "context.span_id": "span-1",
        "name": "Relevance",
        "label": "relevant",
        "score": 0.95,
        "explanation": "The response directly answers the question.",
    },
    {
        "context.span_id": "span-2",
        "name": "Relevance",
        "label": "not_relevant",
        "score": 0.2,
    },
])

response = client.spans.update_evaluations(
    space_id="your-space-id",
    project_name="my-llm-app",
    dataframe=evals_df,
)

print("Updated evaluations successfully")
```

### [​](#batch-evaluation-pattern) Batch Evaluation Pattern


```shiki
# Run async LLM evaluations on existing traces
async def evaluate_traces():
    # Fetch traces to evaluate
    traces = fetch_recent_traces()

    # Run LLM-as-judge evaluations
    eval_results = []
    for trace in traces:
        score = await llm_judge.evaluate(trace)
        eval_results.append({
            "context.span_id": trace.span_id,
            "name": "Quality",
            "score": score,
        })

    # Upload evaluations
    evals_df = pd.DataFrame(eval_results)
    client.spans.update_evaluations(
        space_id="your-space-id",
        project_name="my-llm-app",
        dataframe=evals_df,
    )
```

## [​](#update-annotations) Update Annotations

Add human feedback and annotations to spans.


```shiki
import pandas as pd

annotations_df = pd.DataFrame([
    {
        "context.span_id": "span-1",
        "annotation.Quality.label": "correct",
        "annotation.Quality.score": 1.0,
        "annotation.Quality.text": "Verified by human reviewer",
    },
])

response = client.spans.update_annotations(
    space_id="your-space-id",
    project_name="my-llm-app",
    dataframe=annotations_df,
)

print("Updated annotations successfully")
```

## [​](#update-metadata) Update Metadata

Attach custom metadata to spans for filtering and analysis.


```shiki
import pandas as pd

metadata_df = pd.DataFrame([
    {
        "context.span_id": "span-1",
        "attributes.metadata.customer_id": "cust-456",
        "attributes.metadata.experiment_version": "v2",
        "attributes.metadata.region": "us-west",
    },
])

response = client.spans.update_metadata(
    space_id="your-space-id",
    project_name="my-llm-app",
    dataframe=metadata_df,
)

print("Updated metadata successfully")
```

## [​](#export-spans) Export Spans

Export spans for offline analysis, custom processing, or archival.


```shiki
from datetime import datetime

start_time = datetime.strptime("2024-01-01", "%Y-%m-%d")
end_time = datetime.strptime("2026-01-01", "%Y-%m-%d")

# Export to DataFrame
df = client.spans.export_to_df(
    space_id="your-space-id",
    project_name="my-llm-app",
    start_time=start_time,
    end_time=end_time,
)

print(f"Exported {len(df)} spans")
```

### [​](#export-to-parquet) Export to Parquet


```shiki
client.spans.export_to_parquet(
    space_id="your-space-id",
    project_name="my-llm-app",
    start_time=start_time,
    end_time=end_time,
    path="./spans_export.parquet",
)
```

**Export capabilities:**

* Time-range filtering
* DataFrame or Parquet output
* Efficient Arrow Flight transport for large exports
* Progress bars for long-running exports