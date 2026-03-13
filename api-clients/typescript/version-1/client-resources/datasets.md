---
title: "Datasets"
source: "https://arize.com/docs/api-clients/typescript/version-1/client-resources/datasets"
---

## [​](#list-datasets) List Datasets


```shiki
import { listDatasets } from "@arizeai/ax-client";

const datasets = await listDatasets({
  spaceId: "your_space_id",
  limit: 10,
});
```

## [​](#create-a-dataset) Create a Dataset


```shiki
import { createDataset } from "@arizeai/ax-client";

const dataset = await createDataset({
  spaceId: "your_space_id",
  examples: [{ question: "What is 2+2?", answer: "4", topic: "math" }],
  name: "your_dataset_name",
});
```

## [​](#get-a-dataset) Get a Dataset


```shiki
import { getDataset } from "@arizeai/ax-client";

const dataset = await getDataset({ datasetId: "your_dataset_id" });
```

## [​](#delete-a-dataset) Delete a Dataset


```shiki
import { deleteDataset } from "@arizeai/ax-client";

await deleteDataset({
  datasetId: "your_dataset_id",
});
```

## [​](#list-dataset-examples) List Dataset Examples


```shiki
import { listDatasetExamples } from "@arizeai/ax-client";

const examples = await listDatasetExamples({
  datasetId: "your_dataset_id",
  datasetVersionId: "your_dataset_version_id",
  limit: 10,
});
```

## [​](#append-examples) Append Examples


```shiki
import { appendExamples } from "@arizeai/ax-client";

const dataset = await appendExamples({
  datasetId: "your_dataset_id",
  examples: [
    { question: "What is 3+3?", answer: "6", topic: "math" },
  ],
});
```

## [​](#update-dataset-examples) Update Dataset Examples


```shiki
import { updateExamples } from "@arizeai/ax-client";

const dataset = await updateExamples({
  datasetId: "your_dataset_id",
  examples: [
    {
      id: "your_example_id",
      question: "What is 2+2?",
      answer: "4",
      topic: "math",
    },
  ],
});
```