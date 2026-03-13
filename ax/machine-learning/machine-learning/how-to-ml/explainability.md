---
title: "Explainability"
source: "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/explainability"
---

Explainability tools in our platform provide in-depth insights into how individual features drive model predictions, offering both **global** and **local** perspectives on feature importance and impact. By leveraging SHAP values, users can [analyze feature influence](/docs/ax/machine-learning/machine-learning/how-to-ml/explainability/interpreting-and-analyzing-feature-importance-values) across all predictions to identify high-impact features globally, as well as drill down into local explainability for specific instances. These insights help model owners interpret model behavior, diagnose issues such as drift or performance drops, and understand cohort-specific dynamics that may require tailored model adjustments. With explainability, users can maintain transparency, enhance model trustworthiness, and take proactive steps to refine model performance and fairness.

## [​](#explainability-tutorials) Explainability Tutorials

Examples for logging explainability metrics. Click [here](/docs/ax/machine-learning/machine-learning/how-to-ml/explainability/explainability) for more information on how to log feature importance and use explainability.

|  |  |
| --- | --- |
| SHAP: Guide to Getting Started | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/SHAP/SHAP_Tutorial_Base_Version.ipynb) |
| SHAP: Neural Network on Tabular Data | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/SHAP/SHAP_Values_For_Neural_Network_on_Tabular_Data.ipynb) |
| Surrogate Model Explainability | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/SHAP/Surrogate_Model_Feature_Importance.ipynb) |
| One Hot Encoding Decomposition | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/SHAP/Example_One_Hot_Encoding_Shap_Decomposition.ipynb) |

## [​](#explainability-approaches) Explainability Approaches

Arize supports 2 methods for ingesting and visualizing feature importance

[## Method

User Calculated SHAP](/docs/ax/machine-learning/machine-learning/how-to-ml/explainability/shap)[## Method

Surrogate Model](/docs/ax/machine-learning/machine-learning/how-to-ml/explainability/surrogate-model)