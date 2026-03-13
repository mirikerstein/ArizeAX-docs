---
title: "Experiments"
source: "https://arize.com/docs/api-clients/typescript/version-1/client-resources/experiments"
---

## [​](#list-experiments) List Experiments


```shiki
import { listExperiments } from "@arizeai/ax-client";

const experiments = await listExperiments({
  datasetId: "your_dataset_id",
  limit: 10,
});
```

## [​](#create-an-experiment) Create an Experiment


```shiki
import { createExperiment } from "@arizeai/ax-client";

const experiment = await createExperiment({
  experimentName: "your_experiment",
  datasetId: "your_dataset_id",
  experimentRuns: [{ example_id: "your_example_id", output: "output" }],
});
```

## [​](#get-an-experiment) Get an Experiment


```shiki
import { getExperiment } from "@arizeai/ax-client";

const experiment = await getExperiment({ experimentId: "your_experiment_id" });
```

## [​](#delete-an-experiment) Delete an Experiment


```shiki
import { deleteExperiment } from "@arizeai/ax-client";

await deleteExperiment({ experimentId: "your_experiment_id" });
```

## [​](#list-experiment-runs) List Experiment Runs


```shiki
import { listExperimentRuns } from "@arizeai/ax-client";

const experimentRuns = await listExperimentRuns({
  experimentId: "your_experiment_id",
  limit: 10,
});
```