---
title: "Migrate Experiments Client"
source: "https://arize.com/docs/api-clients/python/version-8/migration/experiments-client"
---

This section covers migrating experiment methods from v7’s `ArizeDatasetsClient` to v8’s `ArizeClient.experiments`.

Version 7

Version 8


```shiki
from arize.experimental.datasets import ArizeDatasetsClient

# v7 api_key parameter took developer key values
client = ArizeDatasetsClient(
    api_key="your-developer-key"  # Developer key (deprecated)
)
```

## [​](#run_experiment) run\_experiment()

The `run_experiment()` method migrates from `client.run_experiment()` to `client.experiments.run()`.

### [​](#parameter-reference) Parameter Reference

| Parameter | v7 | v8 | Changes |
| --- | --- | --- | --- |
| `space_id` | Required | ❌ Removed | Not needed in v8 |
| `experiment_name` | Required | Required | Renamed to `name` |
| `name` | N/A | ✅ Required | Renamed from `experiment_name` |
| `task` | Required | Required | — |
| `dataset_df` | Optional | ❌ Removed | Dataset downloaded automatically in v8, use `dataset_id` |
| `dataset_id` | Optional | Required | Now required; no longer accepts `dataset_name` |
| `dataset_name` | Optional | ❌ Removed | Use `dataset_id` instead |
| `evaluators` | Optional | Optional | — |
| `dry_run` | Optional | Optional | — |
| `dry_run_count` | N/A | ✅ Optional | Number of examples to use in dry run (default 10) |
| `concurrency` | Optional | Optional | — |
| `set_global_tracer_provider` | Optional | Optional | — |
| `exit_on_error` | Optional | Optional | — |

### [​](#side-by-side-comparison) Side-by-Side Comparison

Version 7

Version 8


```shiki
from arize.experimental.datasets import ArizeDatasetsClient

# Client initialization
client = ArizeDatasetsClient(api_key="your-developer-key")

# Run experiment
experiment_id, results_df = client.run_experiment(
    space_id="your-space-id",
    experiment_name="my-experiment",
    task=my_task,
    dataset_id="dataset-123",  # or dataset_name="my-dataset"
    evaluators=my_evaluators,
    dry_run=False,
    concurrency=3,
    set_global_tracer_provider=False,
    exit_on_error=False
)
```

## [​](#log_experiment) log\_experiment()

The `log_experiment()` method migrates from `client.log_experiment()` to `client.experiments.create()`.

### [​](#parameter-reference-2) Parameter Reference

| Parameter | v7 | v8 | Changes |
| --- | --- | --- | --- |
| `space_id` | Required | ❌ Removed | Not needed in v8 |
| `experiment_name` | Required | Required | Renamed to `name` |
| `name` | N/A | ✅ Required | Renamed from `experiment_name` |
| `experiment_df` | Required | Required | Renamed to `experiment_runs` |
| `experiment_runs` | N/A | ✅ Required | Renamed from `experiment_df`; accepts DataFrame or list of dicts |
| `task_columns` | Required | Required | Renamed to `task_fields` |
| `task_fields` | N/A | ✅ Required | Renamed from `task_columns` |
| `evaluator_columns` | Optional | Optional | — |
| `dataset_id` | Optional | Required | Now required; no longer accepts `dataset_name` |
| `dataset_name` | Optional | ❌ Removed | Use `dataset_id` instead |
| `force_http` | N/A | ✅ Optional | Force HTTP upload instead of gRPC (default False) |

### [​](#side-by-side-comparison-2) Side-by-Side Comparison

Version 7

Version 8


```shiki
from arize.experimental.datasets import ArizeDatasetsClient
from arize.experimental.datasets.experiments.types import (
    ExperimentTaskResultColumnNames,
    EvaluationResultColumnNames
)

# Client initialization
client = ArizeDatasetsClient(api_key="your-developer-key")

# Log experiment
experiment_id = client.log_experiment(
    space_id="your-space-id",
    experiment_name="my-experiment",
    experiment_df=results_df,
    task_columns=ExperimentTaskResultColumnNames(
        example_id="example_id",
        result="output"
    ),
    evaluator_columns={
        "accuracy": EvaluationResultColumnNames(
            score="accuracy_score"
        )
    },
    dataset_id="dataset-123"  # or dataset_name="my-dataset"
)
```

## [​](#get_experiment) get\_experiment()

The `get_experiment()` method has a different behavior in v8. In v7, `client.get_experiment()` returned the experiment data including all runs. In v8, `client.experiments.get()` returns only the experiment metadata, while `client.experiments.list_runs()` retrieves the actual experiment runs.

### [​](#parameter-reference-3) Parameter Reference

**For experiment metadata (v8’s `experiments.get()`):**

| Parameter | v7 | v8 | Changes |
| --- | --- | --- | --- |
| `space_id` | Required | ❌ Removed | Not needed in v8 |
| `experiment_id` | Optional | Required | Now required and simplified |
| `experiment_name` | Optional | ❌ Removed | Use `experiment_id` instead |
| `dataset_name` | Optional | ❌ Removed | Use `experiment_id` instead |

**For experiment runs (v8’s `experiments.list_runs()`):**

| Parameter | v7 | v8 | Changes |
| --- | --- | --- | --- |
| `experiment_id` | Optional | Required | — |
| `limit` | N/A | ✅ Optional | Maximum number of runs per page (default 100); ignored if `all=True` |
| `all` | N/A | ✅ Optional | When `True`, retrieves all runs via Flight (bypasses pagination). When `False` (default), uses REST with pagination |

### [​](#side-by-side-comparison-3) Side-by-Side Comparison

Version 7

Version 8


```shiki
from arize.experimental.datasets import ArizeDatasetsClient

# Client initialization
client = ArizeDatasetsClient(api_key="your-developer-key")

# Get experiment data (includes runs)
experiment_df = client.get_experiment(
    space_id="your-space-id",
    experiment_id="exp-123"
)
# Returns: pandas DataFrame with experiment runs

# Or get by name
experiment_df = client.get_experiment(
    space_id="your-space-id",
    experiment_name="my-experiment",
    dataset_name="my-dataset"
)
```

## [​](#delete_experiment) delete\_experiment()

The `delete_experiment()` method migrates from `client.delete_experiment()` to `client.experiments.delete()`.

### [​](#parameter-reference-4) Parameter Reference

| Parameter | v7 | v8 | Changes |
| --- | --- | --- | --- |
| `space_id` | Required | ❌ Removed | Not needed in v8 |
| `experiment_id` | Optional | Required | Now required; no longer accepts `experiment_name` + `dataset_name` |
| `experiment_name` | Optional | ❌ Removed | Use `experiment_id` instead |
| `dataset_name` | Optional | ❌ Removed | Use `experiment_id` instead |

### [​](#side-by-side-comparison-4) Side-by-Side Comparison

Version 7

Version 8


```shiki
from arize.experimental.datasets import ArizeDatasetsClient

# Client initialization
client = ArizeDatasetsClient(api_key="your-developer-key")

# Delete experiment by ID
success, deleted_id = client.delete_experiment(
    space_id="your-space-id",
    experiment_id="exp-123"
)

# Or delete by name
success, deleted_id = client.delete_experiment(
    space_id="your-space-id",
    experiment_name="my-experiment",
    dataset_name="my-dataset"
)
```