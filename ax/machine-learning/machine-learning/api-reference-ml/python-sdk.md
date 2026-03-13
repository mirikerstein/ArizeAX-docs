---
title: "Python SDK"
source: "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/python-sdk"
---

Use the Arize Python package to monitor machine learning predictions to observe your ML models and their features, predicted labels, and actual labels with just a few lines of code.

## [​](#installing-the-package) Installing the package


```shiki
%pip install -q "arize<8.0.0"
```

In addition to the basic functionality installed by the command above, the Arize SDK has additional functionality that can be installed with some extra dependencies:

#### [​](#llm-tracing) LLM Tracing

minimum required for LLM Tracing

With this extra module, Arize can receive your traces and spans to break down your system’s components into discrete inputs and outputs to help debug your LLM application. Learn more [here](/docs/ax/observe/tracing).


```shiki
pip install arize[Tracing]
```

#### [​](#auto-embeddings) Auto Embeddings

minimum required for Auto Embeddings

With this extra module, Arize properly extracts the embeddings depending on your use case, and we return it to you to include in your Pandas DataFrame. Learn more [here](https://docs.arize.com/arize/machine-learning/machine-learning/api-reference-ml/python-sdk/arize.pandas/autoembeddings). To install the Arize package including this functionality:


```shiki
%pip install -q "arize[AutoEmbeddings]<8.0.0"
```

#### [​](#nlp-metrics) NLP Metrics

minimum required for NLP Metrics

With this extra module, Arize helps you calculate evaluation metrics for your NLP Generative tasks. Learn more [here](/docs/ax/machine-learning/machine-learning/api-reference-ml/python-sdk/arize-pandas/llm-evaluation). To install the Arize package including this functionality:


```shiki
%pip install -q "arize[NLP_Metrics]<8.0.0"
```

#### [​](#mimic-explainer) Mimic Explainer

minimum required for Mimic Explainer

With this extra module, Arize allows the user to pass a flag with their request to send data that would produce SHAP values using the surrogate explainability approach. Learn more [here](/docs/ax/machine-learning/machine-learning/how-to-ml/explainability/surrogate-model). To install the Arize package including this functionality:


```shiki
%pip install -q "arize[MimicExplainer]<8.0.0"
```

## [​](#logging-options) Logging Options

The Arize Python SDK offers 2 ways of logging data into the platform:

#### [​](#pandas-batch-logging) Pandas Batch Logging

Designed for logging a batch of your model inferences using Pandas DataFrames. Go to the following page for more information.
[## https://github.com/Arize-ai/docs/blob/main/arize/machine-learning/machine-learning/api-reference-ml/python-sdk/arize.pandas](https://github.com/Arize-ai/docs/blob/main/arize/machine-learning/machine-learning/api-reference-ml/python-sdk/arize.pandas)

#### [​](#single-record-logging) Single Record Logging

Designed for low latency, one-at-a-time, logging of your model inferences. Go to the following page for more information.
[## https://github.com/Arize-ai/docs/blob/main/arize/machine-learning/machine-learning/api-reference-ml/python-sdk/arize.log](https://github.com/Arize-ai/docs/blob/main/arize/machine-learning/machine-learning/api-reference-ml/python-sdk/arize.log)

## [​](#end-of-support-table) End of Support Table

| Major Release | First Released | Latest | Support |
| --- | --- | --- | --- |
| 7.x | June, 2023 | [latest](https://pypi.org/project/arize/) | Ends June 1st, 2026 |
| 6.x | January, 2023 | 6.1.3 | Ends June 1st, 2025 |
| 5.x | August, 2022 | 5.5.0 | Ends November 1st, 2024 |
| 4.x | March, 2022 | 4.2.2 | Ended June 1st, 2024 |
| 3.x | September, 2021 | 3.4.0 | Ended April 1st, 2024 |
| 2.x | March, 2021 | 2.2.1 | Ended July 1st, 2023 |
| 1.x | July, 2020 | 1.2.1 | Ended March 1st, 2022 |
| 0.x | March, 2020 | 0.0.20 | Ended March 1st, 2022 |

## [​](#changelog) Changelog