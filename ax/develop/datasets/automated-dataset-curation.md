---
title: "Auto-add to dataset"
source: "https://arize.com/docs/ax/develop/datasets/automated-dataset-curation"
---

As teams collect more spans, it becomes tedious to manually sift through them to curate high-quality datasets that stay updated. Teams can define rules that automatically add new examples to a dataset whenever incoming spans match your criteria.

## [​](#curate-dataset-from-evaluation-labels) Curate dataset from evaluation labels

After setting up an [evaluation task](ax/evaluate/online-evals) on a project, you can include a post-processing step that automatically adds examples to a dataset based on the evaluation label. For example, if you want to create a dataset of challenging examples where the production LLM hallucinated, you can add all the spans labeled “hallucinated” to your dataset.

## [​](#curate-dataset-from-filters) Curate dataset from filters

Alternatively, instead of using an evaluation label, you can add any example to a dataset that meets basic filter criteria, such as high token count in the LLM output, high latency, or examples where a specific tool was called.