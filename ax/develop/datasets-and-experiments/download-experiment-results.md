---
title: "Get experiment"
source: "https://arize.com/docs/ax/develop/datasets-and-experiments/download-experiment-results"
---

# [​](#get-an-experiment-via-ui) Get an experiment via UI

# [​](#get-an-experiment-via-code) Get an experiment via code

Experiment results can be downloaded as a Dataframe object using the Arize Python client.
See the SDK reference [here](/docs/api-clients/python/overview) for more info.

Python SDK v8

Python SDK v7


```shiki
from arize import ArizeClient

client = ArizeClient(api_key="your-arize-api-key")

# Get experiment object with metadata
experiment = client.experiments.get(experiment_id="your-experiment-id")

# Get individual experiment runs
runs_response = client.experiments.list_runs(experiment_id="your-experiment-id")
for run in runs_response.experiment_runs:
    print(run)
```