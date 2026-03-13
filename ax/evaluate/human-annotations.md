---
title: "Annotations Configs"
source: "https://arize.com/docs/ax/evaluate/human-annotations"
---

Human feedback is often the most nuanced form of evaluation, capturing subtleties that automated methods miss. Even a small number of well-curated annotations can drive meaningful improvements.
**Annotations** are custom labels that can be added to represent this human feedback. They allow teams and subject matter experts to manually label data and curate high-quality datasets. Users can also log feedback directly using [labeling queues](/docs/ax/evaluate/annotation-queues) or our [annotations API](https://arize-client-python.readthedocs.io/en/latest/ml-api/logger.html#arize.pandas.logger.Client.log_annotations).

# [​](#why-are-annotations-critical) Why are annotations critical?

Annotations enable **deep error analysis**, which is the first step toward writing meaningful evals and understanding where performance fall short.

* A well-annotated dataset is essential for **testing and refining eval templates**.
* Annotations also provide a structured way to **capture human feedback** that can be fed back into **prompt optimization** and **fine-tuning**.
* By creating high-quality labeled data, annotations serve as a **reliable ground truth**.

For more on annotations, see [**Hamel’s Evals Blog**](https://hamel.dev/blog/posts/evals-faq/#human-annotation-process).


---

# [​](#what-is-an-annotation-config) What is an Annotation Config?

Annotation Configs allow you to define consistent annotation schemas that can be reused across your workspace, ensuring evaluations are structured and comparable over time.To create a new annotation config, navigate to **Annotation Configs** in the sidebar and click **New Annotation Config**. You’ll then define four key elements:

* **Annotation Name:** Provide a clear, descriptive name for your annotation. This helps others identify its purpose (ex: *Correctness* or *Response Helpfulness*).
* **Annotation Config Type:** Choose how you want to capture feedback
  + **Categorical Options** – Assign predefined labels (e.g., *Correct* / *Incorrect*, *Helpful* / *Unhelpful*).
  + **Continuous Score** – Apply a numeric score or range to quantify performance (e.g., 0–1 for relevance).
  + **Freeform Text** – Enter open-ended feedback for qualitative evaluations.
* **Optimization Direction:** Specify how the annotation is evaluated: **Maximize** when higher scores are better or **Minimize** when lower scores are better
* **Define Labels or Scores:** Depending on your selected type, define the label categories or scoring range. For example: *Correct* (score = 1) and *Incorrect* (score = 0)

# [​](#add-annotations-in-the-ui) Add Annotations in the UI

## [​](#traces) Traces

Annotations can be applied at a per-span level for LLM use cases. Within the span, you can click the icon to annotate. From here, you can choose an existing annotation config or create a new one.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/images/annotate-in-the-ui.mp4)

## [​](#experiments) Experiments

You can annotate experiment results in Arize to capture human feedback. As you iterate and make system changes, this feedback serves as a strong signal for identifying improvements or regressions.

# [​](#create-annotations-via-api) Create Annotations via API

Annotations can also be performed via our Python SDK to attach human feedback.

Note: Annotations can be applied on spans up to 31 days prior to the current day. To apply annotations beyond this lookback window, please reach out to [support@arize.com](mailto:support@arize.com)

These are our sample annotations to be logged:


```shiki
import pandas as pd

# Sample annotation df with multiple annotations
annotations_dataframe = pd.DataFrame({
    "context.span_id": [
        "12345",
        "67890",
    ],
    # Categorical annotation: quality
    "annotation.quality.label": ["good", "excellent"],
    "annotation.quality.updated_by": ["annotator_1", "annotator_2"],

    # Optional notes for each span
    "annotation.notes": [
        "User confirmed the summary was helpful.",
        "Response was clear and accurate.",
    ],
})
```

Python SDK v8

Python SDK v7


```shiki
from arize import ArizeClient

client = ArizeClient(api_key="your-arize-api-key")

response = client.spans.update_annotations(
    space_id="your-arize-space-id",
    project_name="your-project-name",
    dataframe=annotations_dataframe,
    validate=True,
)
```

Annotations Dataframe Schema

The `annotations_dataframe` requires the following columns:

1. `context.span_id`: The unique identifier of the span to which the annotations should be attached.
2. Annotation Columns: Columns following the pattern `annotation.<annotation_name>.<suffix>`:

* `<annotation_name>`: A name for your annotation (e.g., quality, correctness, sentiment). Should be alphanumeric characters and underscores.
* `<suffix>`: Defines the type and metadata of the annotation. Valid suffixes are:
  + `label`: For categorical annotations (e.g., “*good*”, “*bad*”, “*spam*”). The value should be a string.
  + `score`: For numerical annotations (e.g., a rating from 1-5). The value should be numeric (int or float).
  + You must provide at least one `annotation.<annotation_name>.label` or `annotation.<annotation_name>.score` column for each annotation you want to log.
  + `updated_by` (Optional): A string indicating who made the annotation (e.g., “user\_id\_123”, “annotator\_team\_a”). If not provided, the SDK automatically sets this to “SDK Logger”.
  + `updated_at` (Optional): A timestamp indicating when the annotation was made, represented as milliseconds since the Unix epoch (integer). If not provided, the SDK automatically sets this to the current UTC time.
* `annotation.notes` (Optional): A column containing free-form text notes that apply to the entire span, not a specific annotation label/score. The value should be a string.

An example annotation data dictionary would look like:


```shiki
# Assume TARGET_SPAN_ID holds the ID of the span you want to annotate
TARGET_SPAN_ID = "3461a49d-e0c3-469a-837b-d83f4a606543"

annotation_data = {
    "context.span_id": [TARGET_SPAN_ID],
    # Annotation 1: Categorical label, let SDK autogenerate updated_by/updated_at
    "annotation.quality.label": ["good"],
    # Annotation 2: Categorical label, manually set updated_by
    "annotation.relevance.label": ["relevant"],
    "annotation.relevance.updated_by": ["human_annotator_1"],
    # Annotation 3: Numerical score, let SDK autogenerate updated_by/updated_at
    "annotation.sentiment_score.score": [4.5],
    # Optional notes for the span
    "annotation.notes": ["User confirmed the summary was helpful."],
}
annotations_dataframe = pd.DataFrame(annotation_data)
```