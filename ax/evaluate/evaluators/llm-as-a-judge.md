---
title: "LLM as a Judge"
source: "https://arize.com/docs/ax/evaluate/evaluators/llm-as-a-judge"
---

LLM-as-a-Judge is an evaluation approach that uses an LLM to assess the quality of another model’s outputs. LLM evaluation is extremely flexible, because you can specify the rules and criteria in mostly plain language, similar to how you would ask human evaluators to grade your responses.
You can run thousands of evaluations across curated datasets without the need for human intervention. This creates a scalable form of evaluation using only scoring or classification prompts to measure performance.
Arize uses the [Phoenix Evals](http://docs.arize.com/phoenix/evaluation) library which is designed for simple, fast, and accurate LLM-based evaluations.

# [​](#llm-evaluators-in-the-eval-hub) LLM Evaluators in the Eval Hub

LLM-as-a-Judge evaluators are managed in the **Eval Hub** (navigate to **Evaluators** in the left sidebar, then select the **Eval Hub** tab).
Key features of the Eval Hub:

* **Reusable**: Create an evaluator once and use it across multiple tasks
* **Versioning**: Evaluators support version history with commit messages, making it easy to track changes over time
* **LLM Configuration**: Model, provider, and parameters are configured when creating the evaluator—no need to reconfigure for each task
* **Column Mappings**: When adding an evaluator to a task, map template variables to your datasource columns for flexible reuse

To run evaluators on production data, see [Online Evals](/docs/ax/evaluate/online-evals) for creating and managing tasks.

# [​](#components-of-an-llm-eval) Components of an LLM Eval

# [​](#guide-to-creating-an-eval) Guide to Creating an Eval

1

Wherever you notice the highest frequency of problematic traces is a good place to start building evaluations. For example, if you see repeated user messages expressing confusion or dissatisfaction, you might create an evaluation to detect **user frustration** and measure its frequency.

2

Depending on what you want to measure or critique, your evaluation input data may vary. It can include the application’s inputs, outputs, metadata, and/or prompt variables.When selecting data, you can pull from existing traces or isolate specific spans within those traces that are most relevant to the behavior you want to evaluate. This flexibility lets you target evaluations at a narrow scope or apply them broadly across the entire workflow.

3

The prompt template is where you specify your evaluation criteria, input data, and desired output labels from the LLM Judge (ex: correct/incorrect) .Arize AX provides many [pre-built templates](#arize-eval-templates) for common evaluation scenarios, including hallucination detection, agent planning quality, and function calling accuracy. You can also define a [custom evaluation template](/docs/ax/evaluate/evaluators/llm-as-a-judge/custom-evaluators) or ask [**Alyx**](/docs/ax/alyx/meet-alyx) to generate one automatically based on your use case.

4

When the evaluation runs, each row of input data is used to populate the variables in the prompt template.The LLM Judge then executes the evaluation prompt and returns an output label, a numerical score, and (optionally) an explanation.

# [​](#arize-eval-templates) Arize Eval Templates

If you don’t want to start from scratch, Arize has predefined evaluation templates. These prompts are tested against benchmarked datasets.
These are built into [Phoenix Evals](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals) and are an easy way to get reliable evals up and running fast. You can access these templates directly when creating an evaluation in the Arize AX UI, or use them programmatically in code.

[## Hallucination](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/hallucinations)[## Q&A on Retrieved Data](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/q-and-a-on-retrieved-data)[## User Frustration](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/user-frustration)[## Toxicity](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/toxicity)[## Summarization](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/summarization-eval)[## SQL Generation](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/sql-generation-eval)[## Code Generation](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/code-generation-eval)[## Code Readability](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals)[## Tool Calling](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/tool-calling-eval)[## Human vs AI](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/ai-vs-human-groundtruth)[## RAG Relevancy](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/retrieval-rag-relevance)[## Reference Link Correctness](https://arize.com/docs/phoenix/evaluation/running-pre-tested-evals/reference-link-evals)

# [​](#custom-eval-templates) Custom Eval Templates

## [​](#why-use-custom-eval-templates) Why Use Custom Eval Templates?

Custom evaluation criteria and prompt templates let you measure what actually matters for your application—going beyond what generic templates can assess. For example, you might create a custom eval to check for regulatory compliance, tone consistency, or task completion accuracy.
In the guide below, we walk through how to build three types of custom LLM-as-a-Judge evaluators:

* **Categorical Classification Evaluator** – for labelling outputs (ex: “Compliant” vs. “Non-compliant”).
* **Numeric Classification Evaluator** – for scoring responses (ex: rating helpfulness from 1-10).
* **Fully Custom LLM Evaluator** – for more complex evaluations such as multi-step reasoning or domain-specific accuracy.

[## Custom LLM Evaluators Guide](https://arize.com/docs/phoenix/evaluation/how-to-evals/custom-llm-evaluators)