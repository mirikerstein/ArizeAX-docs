---
title: "Evaluate a Math Problem-Solving Agent Using Ragas"
source: "https://arize.com/docs/ax/cookbooks/agents/ragas-agents-cookbook"
---

[## Google Colab](https://colab.research.google.com/github/Arize-ai/tutorials/blob/main/python/cookbooks/phoenix_evals_examples/ragas_retrieval_evals_tutorial.ipynb)
This guide will walk you through the process of creating and evaluating agents using Ragas and Arize. We’ll cover the following steps:

* Build a customer support agent with the OpenAI Agents SDK
* Trace agent activity to monitor interactions
* Generate a benchmark dataset for performance analysis
* Evaluate agent performance using Ragas

## [​](#initial-setup) Initial setup

We’ll setup our libraries, keys, and OpenAI tracing using Phoenix.

### [​](#install-libraries) Install Libraries


```shiki
!pip install -q arize-otel openinference-instrumentation-openai-agents openinference-instrumentation-openai arize-phoenix-evals "arize[Datasets]" --upgrade

!pip install langchain-openai

!pip install -q openai opentelemetry-sdk opentelemetry-exporter-otlp gcsfs nest_asyncio ragas openai-agents --upgrade
```

### [​](#setup-keys) Setup Keys

Next you need to connect to Arize AX and enter the relevant keys.


```shiki
import os
from getpass import getpass
import nest_asyncio

nest_asyncio.apply()


if not os.environ.get("SPACE_ID"):
    os.environ["SPACE_ID"] = getpass("🔑 Enter your Arize AX Space ID: ")

if not os.environ.get("ARIZE_API_KEY"):
    os.environ["ARIZE_API_KEY"] = getpass("🔑 Enter your Arize AX API Key: ")

if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass("🔑 Enter your OpenAI API key: ")
```

### [​](#setup-tracing) Setup Tracing


```shiki
from arize.otel import register
from openinference.instrumentation.openai import OpenAIInstrumentor
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor

# Setup OpenTelemetry via our convenience function
tracer_provider = register(
    space_id= os.environ.get("SPACE_ID"),
    api_key=os.environ.get("ARIZE_API_KEY"),
    project_name="agents-cookbook",
)

# Start instrumentation
OpenAIAgentsInstrumentor().instrument(tracer_provider=tracer_provider)
OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)
```

## [​](#create-your-first-agent-with-the-openai-sdk) Create your first agent with the OpenAI SDK

Here we’ve setup a basic agent that can solve math problems.
We have a function tool that can solve math equations, and an agent that can use this tool.
We’ll use the `Runner` class to run the agent and get the final output.


```shiki
from agents import function_tool, Runner

@function_tool
def solve_equation(equation: str) -> str:
    """Use python to evaluate the math equation, instead of thinking about it yourself.

    Args:"
       equation: string which to pass into eval() in python
    """
    return str(eval(equation))
```


```shiki
from agents import Agent

agent = Agent(
    name="Math Solver",
    instructions="You solve math problems by evaluating them with python and returning the result",
    tools=[solve_equation]
)
```


```shiki
result = await Runner.run(agent, "what is 15 + 28?")

# Run Result object
print(result)

# Get the final output
print(result.final_output)

# Get the entire list of messages recorded to generate the final output
print(result.to_input_list())
```

Now we have a basic agent, let’s evaluate whether the agent responded correctly.

## [​](#evaluating-our-agent) Evaluating our agent

Agents can go awry for a variety of reasons. We can use Ragas to evaluate whether the agent responded correctly. Two Ragas measurements help with this:

1. Tool call accuracy - did our agent choose the right tool with the right arguments?
2. Agent goal accuracy - did our agent accomplish the stated goal and get to the right outcome?

Let’s setup our evaluation by defining our task function, our evaluator, and our dataset.


```shiki
import asyncio
from agents import Runner

# This is our task function. It takes a question and returns the final output and the messages recorded to generate the final output.
async def solve_math_problem(input):
    if isinstance(input, dict):
        input = input.get("question")
    result = await Runner.run(agent, input)
    return {
        "final_output": result.final_output,
        "messages": result.to_input_list()
    }

result = asyncio.run(solve_math_problem("What is 15 + 28?"))
print(result)
```

This is helper code which converts the agent messages into a format that Ragas can use.


```shiki
def conversation_to_ragas_sample(messages, reference_equation=None, reference_answer=None):
    """
    Convert a single conversation into a Ragas MultiTurnSample.

    Args:
        conversation: Dictionary containing conversation data with 'conversation' key
        reference_equation: Optional string with the reference equation for evaluation

    Returns:
        MultiTurnSample: Formatted sample for Ragas evaluation
    """

    from ragas.dataset_schema import MultiTurnSample
    from ragas.messages import HumanMessage, AIMessage, ToolMessage, ToolCall
    import json

    ragas_messages = []
    pending_tool_call = None
    reference_tool_calls = None

    for item in messages:
        role = item.get("role")
        item_type = item.get("type")

        if role == "user":
            ragas_messages.append(HumanMessage(content=item["content"]))
            pending_tool_call = None

        elif item_type == "function_call":
            args = json.loads(item["arguments"])
            pending_tool_call = ToolCall(name=item["name"], args=args)

        elif item_type == "function_call_output":
            if pending_tool_call is not None:
                ragas_messages.append(AIMessage(content="", tool_calls=[pending_tool_call]))
                ragas_messages.append(ToolMessage(
                    content=item["output"],
                    name=pending_tool_call.name,
                    tool_call_id="tool_call_1",
                ))
                pending_tool_call = None
            else:
                print("[WARN] ToolMessage without preceding ToolCall — skipping.")

        elif role == "assistant":
            content = item["content"][0]["text"] if isinstance(item.get("content"), list) else item.get("content", "")
            ragas_messages.append(AIMessage(content=content))
    print("Ragas_messages", ragas_messages)

    if reference_equation:
      # Look for the first function call to extract the actual tool call
      for item in messages:
          if item.get("type") == "function_call":
              args = json.loads(item["arguments"])
              reference_tool_calls = [ToolCall(name=item["name"], args=args)]
              break

      return MultiTurnSample(
          user_input=ragas_messages,
          reference_tool_calls=reference_tool_calls
      )

    elif reference_answer:
        return MultiTurnSample(
            user_input=ragas_messages,
            reference=reference_answer
        )

    else:
        return MultiTurnSample(user_input=ragas_messages)
```

See all 70 lines


```shiki
# Here is an example of the function in action
sample = conversation_to_ragas_sample(
     # This is a list of messages recorded for "Calculate 15 + 28."
    result["messages"],
    reference_equation="15 + 28",
    reference_answer="43"
)
print(sample)
```

Now let’s setup our evaluator. We’ll import both metrics we’re measuring from Ragas, and use the `multi_turn_ascore(sample)` to get the results.
The `AgentGoalAccuracyWithReference` metric compares the final output to the reference to see if the goal was accomplished.
The `ToolCallAccuracy` metric compares the tool call to the reference tool call to see if the tool call was made correctly.


```shiki
from ragas.metrics import AgentGoalAccuracyWithReference, ToolCallAccuracy
from ragas.llms import LangchainLLMWrapper
from langchain_openai import ChatOpenAI

#Setup evaluator LLM and metrics
async def tool_call_evaluator(input, output):
    if isinstance(output, dict):
        output = output.get("messages")
    sample = conversation_to_ragas_sample(output, reference_equation=input)
    tool_call_accuracy = ToolCallAccuracy()
    score = await tool_call_accuracy.multi_turn_ascore(sample)
    return score


async def goal_evaluator(input, output):
    sample = conversation_to_ragas_sample(output.get("messages"), reference_answer = output.get("final_output"))
    evaluator_llm = LangchainLLMWrapper(ChatOpenAI(model="gpt-4o"))
    goal_accuracy = AgentGoalAccuracyWithReference(llm=evaluator_llm)
    score = await goal_accuracy.multi_turn_ascore(sample)
    return score
```

See all 21 lines

## [​](#create-synthetic-dataset-of-questions) Create synthetic dataset of questions

Using the template below, we’re going to generate a dataframe of 10 questions we can use to test our math problem solving agent.


```shiki
MATH_GEN_TEMPLATE = """
You are an assistant that generates diverse math problems for testing a math solver agent.
The problems should include:

Basic Operations: Simple addition, subtraction, multiplication, division problems.
Complex Arithmetic: Problems with multiple operations and parentheses following order of operations.
Exponents and Roots: Problems involving powers, square roots, and other nth roots.
Percentages: Problems involving calculating percentages of numbers or finding percentage changes.
Fractions: Problems with addition, subtraction, multiplication, or division of fractions.
Algebra: Simple algebraic expressions that can be evaluated with specific values.
Sequences: Finding sums, products, or averages of number sequences.
Word Problems: Converting word problems into mathematical equations.

Do not include any solutions in your generated problems.

Respond with a list, one math problem per line. Do not include any numbering at the beginning of each line.
Generate 10 diverse math problems. Ensure there are no duplicate problems.
"""
```

See all 18 lines


```shiki
import nest_asyncio
import pandas as pd
from phoenix.evals import OpenAIModel

nest_asyncio.apply()
pd.set_option("display.max_colwidth", 500)

# Initialize the model
model = OpenAIModel(model="gpt-4o", max_tokens=1300)

# Generate math problems
resp = model(MATH_GEN_TEMPLATE)

# Create DataFrame
split_response = resp.strip().split("\n")
math_problems_df = pd.DataFrame(split_response, columns=["question"])
math_problems_df = math_problems_df[math_problems_df['question'].str.strip() != ""]

print(math_problems_df)
```

See all 19 lines

Now let’s use this dataset and run it with the agent.


```shiki
import asyncio
from agents import Runner
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter


# Run agent on all problems and collect conversation history
conversations = []
for idx, row in math_problems_df.iterrows():
    result = asyncio.run(solve_math_problem(row["question"]))
    conversations.append({
        "question": row["question"],
        "final_output": result["final_output"],
        "messages": result["messages"]
    })

print(f"Processed {len(conversations)} problems")
print(conversations)
```

See all 18 lines

## [​](#create-an-experiment) Create an experiment

With our dataset of questions we generated above, we can use our experiments feature to track changes across models, prompts, parameters for our agent.
Let’s create this dataset and upload it into the platform.


```shiki
# Note: This example uses Python SDK v7
from arize.experimental.datasets import ArizeDatasetsClient
import pandas as pd
from uuid import uuid1
from arize.experimental.datasets.utils.constants import GENERATIVE


client = ArizeDatasetsClient(api_key= os.environ.get("ARIZE_API_KEY"))


dataset_df = pd.DataFrame({
    "id": [f"id_{i}" for i in range(len(conversations))],
    "question": [conv["question"] for conv in conversations],
    "attributes.input.value": [conv["question"] for conv in conversations],
    "attributes.output.value": [conv["final_output"] for conv in conversations],
})
dataset_name = "math-questions-" + str(uuid1())[:5]

dataset = client.create_dataset(
    space_id=os.environ.get("SPACE_ID"),
    dataset_name=dataset_name,
    data = dataset_df,
    dataset_type = GENERATIVE,
)

print(dataset_df.head())
```

See all 26 lines

Finally, we run our experiment and view the results.


```shiki
experiment_id, experiment_df = client.run_experiment(
    space_id=os.environ.get("SPACE_ID"),
    dataset_id=dataset,
    task=solve_math_problem,
    evaluators=[goal_evaluator, tool_call_evaluator],
    experiment_name="ragas-agent",
    dry_run = True,
)
```