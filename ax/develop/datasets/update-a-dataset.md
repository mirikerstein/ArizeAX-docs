---
title: "Update a dataset"
source: "https://arize.com/docs/ax/develop/datasets/update-a-dataset"
---

# [​](#update-a-dataset-via-ui) Update a dataset via UI

You can also add rows to your dataset manually in the UI. Click the **(+ Example)** button to add a row, then edit its attributes directly in the interface.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/videos/update-dataset-ui.mp4)

---

# [​](#update-a-dataset-via-code) Update a dataset via Code

You can add new examples to an existing dataset programmatically. Datasets are version-controlled, so you can still access previous versions.

* **Version 7:** Use `update_dataset()` to replace the dataset with a new version containing your data.
* **Version 8:** Use `append_examples()` to add new examples to the latest dataset version. Ability to update existing examples is coming soon.

Python SDK v8

Python SDK v7


```shiki
from arize import ArizeClient

client = ArizeClient(api_key="your-arize-api-key")
client.datasets.append_examples(dataset_id="your-dataset-id", examples=df)
```

See [here](/docs/api-clients/python/version-8/client-resources/datasets#append-dataset-examples) for more details on `append_examples`, see


---