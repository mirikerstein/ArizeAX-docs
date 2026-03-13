---
title: "Integrations: ML"
source: "https://arize.com/docs/ax/machine-learning/machine-learning/integrations-ml"
---

## [​](#data-ingestion-integrations) Data Ingestion Integrations

| Files | Tables | SDK |
| --- | --- | --- |
| [**AWS S3**](/docs/ax/machine-learning/machine-learning/integrations-ml/aws-s3-example) | [**Databricks**](/docs/ax/machine-learning/machine-learning/integrations-ml/databricks) | [**Python**](/docs/ax/machine-learning/machine-learning/how-to-ml/upload-data-to-arize/log-directly-via-sdk-api) |
| [**Azure Blob Storage**](/docs/ax/machine-learning/machine-learning/integrations-ml/azure-example) | [**Google BigQuery**](/docs/ax/machine-learning/machine-learning/integrations-ml/google-bigquery) | [**Java**](/docs/ax/machine-learning/machine-learning/api-reference-ml/java-sdk) |
| [**Google Cloud Storage**](/docs/ax/machine-learning/machine-learning/integrations-ml/gcs-example) | [**Snowflake**](/docs/ax/machine-learning/machine-learning/integrations-ml/snowflake) |  |
| [**Local file upload**](/docs/ax/machine-learning/machine-learning/how-to-ml/upload-data-to-arize/ui-drag-and-drop) |  |  |

## [​](#monitoring-integrations) Monitoring Integrations

[## Slack](/docs/ax/observe/production-monitoring/alerting-integrations/slack)
[## OpsGenie](/docs/ax/observe/production-monitoring/alerting-integrations/opsgenie)
[## PagerDuty](/docs/ax/observe/production-monitoring/alerting-integrations/pagerduty)
[## Airflow Retrain](/docs/ax/machine-learning/machine-learning/integrations-ml/airflow-retrain)
[## Amazon EventBridge Retrain](/docs/ax/machine-learning/machine-learning/integrations-ml/amazon-eventbridge)

## [​](#mlops-partner-integrations) MLOps Partner Integrations

Arize integrates with platforms across the MLOps toolchain. Don’t see a platform you use? Reach out to add yours or ask our team to help!

| ML Platform | Description | Example Integration | Blog |
| --- | --- | --- | --- |
| Algorithmia | MLOps platform with APIs to serve, host and manages models | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Algorithmia_Integration.ipynb) | [Blog](https://arize.com/blog/arize-ai-partners-with-algorithmia/) |
| Anyscale | Integration tutorial for Anyscale’s LLM Endpoints offering | [Colab Link](https://colab.research.google.com/gist/PubliusAu/1298e5ddadade67f88081577aa8c2a36/arize_anyscale_endpoints_integration_2023.ipynb) | [Blog](https://arize.com/blog/anyscale-endpoints-code-along/) |
| Azure ML & Databricks | Using Arize in an Azure ML Databricks workflow | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Databricks_MLFlow_AzureML.ipynb) |  |
| Bento ML | Use Bento’s ML service platform to turn ML models into production-worthy prediction services | [Tutorial Blog](https://arize.com/blog/supercharge-production-ml-with-bentoml-and-arize-ai/) |  |
| CML | Integrate Arize into the CI/CD workflow - Run checks on every new model version | [Example here](https://docs.arize.com/arize/api-reference/integrations/ci-cd-cml) |  |
| Deepnote | Deepnote is a Data Science Collaboration Platform | [Deepnote Link](https://deepnote.com/workspace/alan-chen-05e40e3e-782c-44f2-a210-7e43f93a48cb/project/ArizeDeepnoteIntegration-tMLJE8-CSuC32iQ22xINGg/%2Fnotebook.ipynb) |  |
| Feast | Monitor & Troubleshoot any data inconsistency issue with feature stores Arize. | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Feast_v1.ipynb) | [Blog](https://arize.com/blog/feast-and-arize-supercharge-feature-management-and-model-monitoring-for-mlops/) |
| Google Cloud ML (Vertex AI) | Integrate Arize with Vertex AI | Available on Request | [Blog](https://cloud.google.com/blog/products/ai-machine-learning/arize-ai-expands-partnership-with-google-cloud) |
| Hugging Face | Use Arize to monitor embeddings generated from Hugging Face NLP or Transformer models | [Overview](/docs/ax/machine-learning/machine-learning/integrations-ml/integrations/hugging-face) [NLP Classification](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/Embeddings/NLP/Arize_Tutorial_NLP_Sentiment_Classification_HuggingFace.ipynb) [NLP NER](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/Embeddings/NLP/Arize_Tutorial_NLP_Named_Entity_Recognition_HuggingFace.ipynb) [Image Classification](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/Embeddings/CV/Arize_Tutorial_CV_Image_Classification_HuggingFace.ipynb) | [Blog](https://arize.com/blog/arize-hugging-face/) |
| Kafka | Use Arize Pandas SDK to consumes micro-batches of predictions | [Example here](/docs/ax/machine-learning/machine-learning/integrations-ml/connecting-to-kafka) | [Blog](/docs/ax/machine-learning/machine-learning/integrations-ml/connecting-to-kafka) |
| MLFlow | Integrating Arize and MLflow to track the model across experimentation and deployment | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_MLflow.ipynb) | [Blog](https://arize.com/blog/getting-to-know-mlflow/) |
| Neptune | Integrate Arize on models built using Neptune | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Neptune.ipynb) | [Blog](https://arize.com/blog/model-monitoring-continuous-improvements-for-ml-models/) |
| OpenAI | Build unstructured models with OpenAI | [Colab Link (NLP)](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/Embeddings/NLP/Arize_Tutorial_NLP_Sentiment_Classification_OpenAI.ipynb) | [Blog](https://arize.com/blog/arize-ai-openai/) |
| Paperspace | Integrate Arize on models built using Paperspace |  | [Blog](https://arize.com/blog/arize-ai-and-paperspace-partnership/) |
| PySpark | To log Spark DataFrames, which have `rdds` as their underlying structure, we will use `mapInPandas` to log them to arize. | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Arize_Tutorials/Log_Examples/Arize_Tutorial_PySpark.ipynb) |  |
| Ray Serve (Anyscale) | Arize can be easily integrated with Ray Serve with at single entry point during `ray.serve.deployment` | [Overview](https://docs.arize.com/arize/api-reference/integrations/anyscale-ray-serve) | [Blog](https://arize.com/blog/ray-arize-productionize-ml-for-scale-and-usability/) |
| Sagemaker |  | [Batch](https://docs.arize.com/arize/api-reference/integrations/sagemaker-python/batch) [Real-Time](https://docs.arize.com/arize/api-reference/integrations/sagemaker-python/realtime) |  |
| Spell | Combine Spell model servers with Arize model observability | [Overview](https://docs.arize.com/arize/api-reference/integrations/spell) [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Spell_Integration.ipynb) | [Blog](https://medium.com/arize-ai/arize-ai-partners-with-spell-to-bring-ml-observability-to-the-spell-platform-98312b58fecc) |
| UbiOps | Arize platform can easily integrate with UbiOps to enable model observability, explainability, and monitoring. | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_UbiOps_Integration.ipynb) | [Blog](https://arize.com/blog/arize-partners-with-ubiops/) |
| Weights & Biases | Integrating Arize and W&B to track the model across experimentation and deployment | [Colab Link](https://colab.research.google.com/github/Arize-ai/tutorials_python/blob/main/Partnerships/Arize_Tutorial_Wandb_Integration.ipynb#scrollTo=z8JPQlW4nVMx) |  |