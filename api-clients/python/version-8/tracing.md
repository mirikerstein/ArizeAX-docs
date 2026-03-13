---
title: "OpenTelemetry Tracing"
source: "https://arize.com/docs/api-clients/python/version-8/tracing"
---

Instrument your LLM applications with OpenTelemetry-based tracing. Capture every call to LLMs, retrievers, agents, and tools automatically.

## [​](#quick-start) Quick Start


```shiki
from arize.otel import register
from openinference.instrumentation.openai import OpenAIInstrumentor

# Setup OpenTelemetry
tracer_provider = register(
    space_id="your-space-id",
    api_key="your-api-key",
    project_name="my-llm-app",
)

# Instrument your LLM library
OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)

# Your LLM calls are now automatically traced
```

**Supported frameworks:** OpenAI, LangChain, LlamaIndex, Anthropic, Bedrock, and more through OpenInference instrumentors.
**Learn more:** [Tracing Documentation](https://docs.arize.com/arize/observe/tracing)