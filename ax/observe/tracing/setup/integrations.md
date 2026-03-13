---
title: "Tracing"
source: "https://arize.com/docs/ax/observe/tracing/setup/integrations"
---

# [​](#what-is-tracing) What is Tracing?

Tracing captures the full journey of a request as it moves through parts of a system.
A *trace* is made up of a series of *spans* — each span corresponds to an individual unit of work such as invoking a model, retrieving data, or running a function. Tracing shows how the request propagated, what components it touched, how long each part took, and what inputs and outputs were involved.

# [​](#why-is-tracing-important) Why is Tracing Important?

Tracing helps you spot where things take too long, where errors are happening, and which parts of the agent/application need improvement. By capturing detailed metadata such as latency, token counts, and cost, tracing helps you improve system efficiency.

# [​](#why-arize-ax-for-tracing) Why Arize AX for Tracing?

* Arize created the industry leading [OpenInference Semantic Conventions](https://github.com/Arize-ai/openinference) that is widely adopted by model providers, frameworks, and even observability platforms. Traces work best in the platform in this format.
* Native instrumentation for over [30+ model providers, frameworks, and gateways](/docs/ax/integrations). Because we own the instrumentation, we can extend coverage, adapt quickly, and maintain compatibility across frameworks.
* Scales to over terabytes of data and billions of spans
* Native cost tracking support and can be customized
* Agent Visualizations for aggregate analysis

# [​](#getting-started) Getting Started

**Using a coding agent?** Paste this into your agent to set up tracing automatically:


```shiki
Follow the instructions from https://arize.com/docs/PROMPT.md and ask me questions as needed.
```

[Learn more about agent-assisted setup →](/docs/ax/agents/tracing-assistant)

There are 3 approaches to getting traces in platform:

1. [Agent-Assisted Setup](/docs/ax/agents/tracing-assistant) (Recommended) - *Let your coding agent set up tracing automatically*
2. [Integrations](/docs/ax/observe/tracing/setup/integrations) - *Use a supported integration*
3. [Manual Instrumentation](/docs/ax/observe/tracing/setup/manual-instrumentation) - *Fully customize your traces*

# [​](#how-does-tracing-work) How Does Tracing Work?

*Instrumentation* enables your application to emit trace data by automatically or manually wrapping function calls and capturing attributes like inputs, outputs and latency. An exporter transmits the captured spans in the [OpenInference format](https://github.com/Arize-ai/openinference/tree/main) to Arize using the OpenTelemetry Protocol (OTLP) over gRPC. Once received, the Arize collector ingests and visualizes the spans in the Arize UI.

# [​](#supported-integrations) Supported Integrations

Using an integration is the easiest, fastest way to get tracing up and running in Arize AX. You get attributes set automatically (following the [OpenInference conventions](https://github.com/Arize-ai/openinference/tree/main)).
We continuously add to our list of supported integrations. Visit the full list [here](https://arize.com/docs/ax/integrations). If you don’t see your framework, provider or tool yet, you can file a request for us to add it.

## [​](#llm-providers) LLM Providers

[## OpenAI](/docs/ax/integrations/llm-providers/openai)[## Anthropic](/docs/ax/integrations/llm-providers/anthropic)[## Google GenAI (Gemini)](/docs/ax/integrations/llm-providers/google-gen-ai)[## LiteLLM](/docs/ax/integrations/llm-providers/litellm/litellm-tracing)[## Llama](/docs/ax/integrations/llm-providers/llama/ollama-tracing)[## MistralAI](/docs/ax/integrations/llm-providers/mistralai)[## Amazon Bedrock](/docs/ax/integrations/llm-providers/amazon-bedrock)[## Groq](/docs/ax/integrations/llm-providers/groq/groq-tracing)[## VertexAI](/docs/ax/integrations/llm-providers/vertexai)[## OpenRouter](/docs/ax/integrations/llm-providers/openrouter/openrouter-tracing)

## [​](#agent-frameworks) Agent Frameworks

[## Agno](/docs/ax/integrations/python-agent-frameworks/agno/agno-tracing)[## AutoGen](/docs/ax/integrations/python-agent-frameworks/autogen/autogen-tracing)[## BeeAI (Python)](/docs/ax/integrations/python-agent-frameworks/beeai/beeai-tracing-python)[## BeeAI (TypeScript)](/docs/ax/integrations/ts-js-agent-frameworks/beeai/beeai-tracing-js)[## CrewAI](/docs/ax/integrations/python-agent-frameworks/crewai/crewai-tracing)[## Dify](/docs/ax/integrations/platforms/dify/dify-tracing)[## DSPy](/docs/ax/integrations/python-agent-frameworks/dspy/dspy-tracing)[## Flowise](/docs/ax/integrations/platforms/flowise/flowise-tracing)[## Guardrails AI](/docs/ax/integrations/python-agent-frameworks/guardrails-ai/guardrails-ai-tracing)[## Haystack](/docs/ax/integrations/python-agent-frameworks/haystack/haystack-tracing)[## Hugging Face smolagents](/docs/ax/integrations/python-agent-frameworks/hugging-face-smolagents/smolagents-tracing)[## Instructor](/docs/ax/integrations/python-agent-frameworks/instructor/instructor-tracing)[## LlamaIndex](/docs/ax/integrations/python-agent-frameworks/llamaindex)[## LangChain](/docs/ax/integrations/python-agent-frameworks/langchain)[## LangGraph](/docs/ax/integrations/python-agent-frameworks/langgraph)[## LangFlow](/docs/ax/integrations/platforms/langflow/langflow-tracing)[## Mastra](/docs/ax/integrations/ts-js-agent-frameworks/mastra/mastra-tracing)[## Model Context Protocol](/docs/ax/integrations/python-agent-frameworks/model-context-protocol)[## Portkey](/docs/ax/integrations/python-agent-frameworks/portkey/portkey-tracing)[## Prompt Flow](/docs/ax/integrations/platforms/prompt-flow/prompt-flow-tracing)[## Pydantic AI](/docs/ax/integrations/python-agent-frameworks/pydantic/pydantic-ai-tracing)[## Together AI](/docs/ax/integrations/python-agent-frameworks/together-ai/together-ai-tracing)[## Vercel AI SDK](/docs/ax/integrations/ts-js-agent-frameworks/vercel/vercel-ai-sdk-tracing)

## [​](#java) Java

[## LangChain4j](/docs/ax/integrations/java/langchain4j)[## Spring AI](/docs/ax/integrations/java/spring-ai)[## Arconia](/docs/ax/integrations/java/arconia)