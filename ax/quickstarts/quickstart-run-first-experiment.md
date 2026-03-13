---
title: "Quickstart: Run First Experiment"
source: "https://arize.com/docs/ax/quickstarts/quickstart-run-first-experiment"
---

Experiments in Arize AX help you compare prompts, models, or configurations to understand what performs best. You can run structured tests, log results, and visualize outcomes side-by-side — all within the same workspace.
**Choose your path to getting started:** follow the step-by-step guide to set up and run your first experiment, or jump straight into [example cookbooks](https://arize.com/docs/ax/cookbooks/experiments) and datasets to explore how experiments work in action.

[## Run an Experiment through the UI](/docs/ax/quickstarts/quickstart-run-first-experiment#experiments-ui)[## Run an Experiment using Code](/docs/ax/quickstarts/quickstart-run-first-experiment#experiments-code)

# [​](#experiments-ui) Experiments (UI)

## [​](#1-upload-a-csv-as-a-dataset) 1. Upload a CSV as a dataset

Download this [sample CSV](https://storage.googleapis.com/arize-phoenix-assets/assets/docs/inventions_dataset.csv) and upload it into the UI.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/videos/create-dataset-csv.mp4)

## [​](#2-test-a-prompt-in-playground) 2. Test a prompt in playground

Load the dataset you created into prompt playground, and run it to see your results. Once you’ve finished the run, you can save it as an experiment to track your changes.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/videos/experiments-playground.mp4)

## [​](#3-run-an-evaluator-on-your-playground-experiments) 3. Run an evaluator on your playground experiments

Create a task to run evaluations on your experiment results. Arize AX will run the evaluator task in the background as soon as you create the task.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/videos/create-an-eval.mp4)

## [​](#4-optional-compare-experiments) 4. (optional) **Compare experiments**

With **Diff Mode** enabled, you can compare experiments side-by-side to easily spot improvements and regressions. [Learn more](/docs/ax/develop/datasets-and-experiments/compare-experiments)Congratulations! You just made, saved, and ran your first experiment. [**Next Steps**](#next-steps)

# [​](#experiments-code) Experiments (Code)

## [​](#1-install-dependencies-&-set-your-api-keys-+-space-id) 1. Install dependencies & set your API Keys + Space ID


```shiki
pip install arize openai pandas 'arize-phoenix[evals]'
```

**Setup client**
Grab your Arize AX Space ID and API key from the Settings page.

Python SDK v8

Python SDK v7


```shiki
from arize import ArizeClient

client = ArizeClient(api_key=ARIZE_API_KEY)
```

## [​](#2-create-your-dataset) 2. Create your dataset

Datasets are useful groupings of data points you want to use for test cases. You can [create datasets](/docs/ax/develop/datasets) through code, using LLMs to auto-generate them, or by importing spans using the Arize AX UI. Here’s an example of creating them with code:

Python SDK v8

Python SDK v7


```shiki
import pandas as pd

# Example dataset
inventions_dataset = pd.DataFrame({
    "attributes.input.value": ["Telephone", "Light Bulb"],
    "attributes.output.value": ["Alexander Graham Bell", "Thomas Edison"],
})

# Create Arize AX dataset
dataset = client.datasets.create(
    space_id=ARIZE_SPACE_ID,
    name="test_dataset",
    examples=[row.to_dict() for _, row in inventions_dataset.iterrows()],
)
dataset_id = dataset.id
```

## [​](#3-define-a-task) 3. Define a task

Define the LLM task to be tested against your dataset here. This could be structured data extraction, SQL generation, chatbot response generation, search, or any task of your choosing.
The input is the dataset\_row so you can access the variables in your dataset, and the output is a string.
Learn more about [how to create a task](/docs/ax/develop/datasets-and-experiments/run-experiment) for an experiment.


```shiki
import openai

def answer_question(dataset_row) -> str:
    invention = dataset_row.get("attributes.input.value")# ex: "Telephone"
    openai_client = openai.OpenAI()

    response = openai_client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": f"Who invented {invention}?"}],
        max_tokens=20,
    )

    return response.choices[0].message.content
```

## [​](#4-optional-define-your-evaluators) 4. (optional) Define your evaluators

An evaluator is any function that (1) takes the task output and (2) returns an assessment. This gives you tremendous flexibility to [write your own LLM judge](/docs/ax/evaluate/evaluators/llm-as-a-judge) using a custom template, or use [code-based evaluators](/docs/ax/evaluate/evaluators/code-evaluations).
Read more about [creating evaluators](/docs/ax/develop/datasets-and-experiments/create-an-experiment-evaluator) for experiments.

Python SDK v8

Python SDK v7


```shiki
from arize.experiments import EvaluationResult

def is_correct(output, dataset_row):
    expected = dataset_row.get("attributes.output.value")
    correct = expected in output
    return EvaluationResult(
        score=int(correct),
        label="correct" if correct else "incorrect",
        explanation="Evaluator explanation here"
    )
```

## [​](#5-run-the-experiment) 5. Run the experiment

To run an experiment, you need to specify the space you are logging it to, the dataset\_id, the task you would like to run, and the list of evaluators defined on the output. This also logs the traces to Arize AX so you can debug each run.
You can specify `dry_run=True` , which does not log the result to Arize. You can also specify `exit_on_error=True` , which makes it easier to debug when an experiment doesn’t run correctly.

Python SDK v8

Python SDK v7


```shiki
client.experiments.run(
    name="basic-experiment",
    dataset_id=dataset_id,
    task=answer_question,
    evaluators=[is_correct],
    concurrency=10,
    exit_on_error=False,
    dry_run=False,
)
```

## [​](#6-view-the-experiment-result-in-arize-ax) 6. View the experiment result in Arize AX

Navigate to the dataset in the UI and see the experiment output table.Congratulations! You just made, saved, and ran your first experiment.

## [​](#next-steps) Next steps

Dive deeper into the following topics to keep improving your LLM application!

[## Datasets Concepts](/docs/ax/develop/datasets)[## Experiments Concepts](/docs/ax/develop/datasets-and-experiments)[## CI/CD with Experiments](/docs/ax/develop/datasets-and-experiments/ci-cd-for-automated-experiments)