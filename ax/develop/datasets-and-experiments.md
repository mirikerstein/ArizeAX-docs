---
title: "Experiments"
source: "https://arize.com/docs/ax/develop/datasets-and-experiments"
---

**Experiments** help systematically test changes in LLM applications using a curated dataset. You can run your inputs through updated prompts or models and assess the outputs using evaluators.
Storing each experiment run independently ensures a reliable record of your work. This makes it easy to compare runs side by side, track progress over time, and validate improvements with confidence.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/videos/experiments_overview_arize.mp4)

# [​](#understand-performance-through-experiments) Understand Performance Through Experiments

Experiments in Arize give you a structured way to measure and improve your LLM application. By combining **datasets, tasks, and evaluators**, you can test on any data and understand performance.

## [​](#datasets) **Datasets**

A dataset in Arize is the foundation for reliably testing and evaluating your LLM application. It organizes real-world and edge case examples in a structured format. You can turn any data into a dataset, including sample conversations, logs, synthetic edge cases, and more.
Each example in a dataset can contain input messages, expected outputs, metadata, or any other tabular data you would like to observe and test.
[## Datasets](/docs/ax/develop/datasets)

## [​](#tasks) **Tasks**

A task defines the function you want to run on a dataset. Simply put, it takes an input from your dataset and produces an output.
The task function typically mirrors LLM behavior such as generating outputs, classifying inputs, or editing text. Defining tasks let you systematically measure how your application performs across various examples in your dataset.
[## Run Experiment](/docs/ax/develop/datasets-and-experiments/run-experiment)

## [​](#evaluators) **Evaluators**

An evaluator is a function that takes the input and output of a task and provides an assessment. This serves as the measure of success for your experiment. You can define multiple evaluators, from LLM-based judges to code-based checks, to capture different metrics.
In Arize, evaluators can be set up and run in the UI or defined in code. Progress is tracked with charts that show how evaluator scores change over time. [Experiment Comparison](/docs/ax/develop/datasets-and-experiments/compare-experiments) features also make it easy to see evaluator scores side-by-side to identify improvements or regressions across the dataset.
[## Create Experiment Evaluator](/docs/ax/develop/datasets-and-experiments/create-an-experiment-evaluator)

## [​](#learn-more) Learn More

[## Quickstart

Create your first experiment](/docs/ax/quickstarts/quickstart-run-first-experiment)[## Learn about Evals

Understand where to deploy different kinds of evals](/docs/ax/evaluate/evaluation-concepts)[## Cookbooks

Explore end-to-end walkthroughs for running experiments](/docs/ax/cookbooks/experiments)