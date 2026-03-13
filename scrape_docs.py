#!/usr/bin/env python3
"""Scrape Arize AX docs and save as markdown files."""

import os
import re
import time
import requests
from bs4 import BeautifulSoup
import markdownify

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://arize.com/docs/ax"

URLS = [
    # Overview & Quickstarts
    "https://arize.com/docs/ax",
    "https://arize.com/docs/ax/quickstarts",
    "https://arize.com/docs/ax/quickstarts/quickstart-tracing",
    "https://arize.com/docs/ax/quickstarts/quickstart-write-first-eval",
    "https://arize.com/docs/ax/quickstarts/quickstart-run-first-experiment",
    "https://arize.com/docs/ax/quickstarts/quickstart-prompt-playground",
    "https://arize.com/docs/ax/arize-ai-for-agents",

    # Alyx
    "https://arize.com/docs/ax/alyx/our-vision-for-alyx",
    "https://arize.com/docs/ax/alyx/arize-copilot",
    "https://arize.com/docs/ax/agents/tracing-assistant",
    "https://arize.com/docs/ax/alyx/arize-copilot/trace-analysis-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/playground-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/eval-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/search-bar-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/traces-page-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/dataset-page-agent",
    "https://arize.com/docs/ax/alyx/arize-copilot/arizeql-generator",

    # Develop - Datasets
    "https://arize.com/docs/ax/develop/datasets",
    "https://arize.com/docs/ax/develop/datasets/how-to-datasets",
    "https://arize.com/docs/ax/develop/datasets/update-a-dataset",
    "https://arize.com/docs/ax/develop/datasets/export-a-dataset",
    "https://arize.com/docs/ax/develop/datasets/automated-dataset-curation",

    # Develop - Experiments
    "https://arize.com/docs/ax/develop/datasets-and-experiments",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/run-experiment",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/log-experiment",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/create-an-experiment-evaluator",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/compare-experiments",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/download-experiment-results",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/ci-cd-for-automated-experiments",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/ci-cd-for-automated-experiments/github-action-basics",
    "https://arize.com/docs/ax/develop/datasets-and-experiments/ci-cd-for-automated-experiments/gitlab-ci-cd-basics",

    # Prompts - Prompt Hub
    "https://arize.com/docs/ax/prompts/prompt-hub",
    "https://arize.com/docs/ax/prompts/prompt-hub/create-a-prompt",
    "https://arize.com/docs/ax/prompts/prompt-hub/version-control",

    # Prompts - Prompt Playground
    "https://arize.com/docs/ax/prompts/prompt-playground",
    "https://arize.com/docs/ax/prompts/prompt-playground/save-playground-outputs-as-an-experiment",
    "https://arize.com/docs/ax/prompts/prompt-playground/production-replay",
    "https://arize.com/docs/ax/prompts/prompt-playground/compare-prompts-side-by-side",
    "https://arize.com/docs/ax/prompts/prompt-playground/using-tools-in-playground",
    "https://arize.com/docs/ax/prompts/prompt-playground/image-inputs-in-playground",
    "https://arize.com/docs/ax/prompts/prompt-playground/saving-and-managing-playground-views",

    # Prompts - Prompt Optimization
    "https://arize.com/docs/ax/prompts/prompt-optimization",
    "https://arize.com/docs/ax/prompts/prompt-optimization/prompt-learning",
    "https://arize.com/docs/ax/prompts/prompt-optimization/prompt-learning-sdk",
    "https://arize.com/docs/ax/prompts/prompt-optimization/ai-powered-prompt-builder",

    # Evaluate - Evaluators
    "https://arize.com/docs/ax/evaluate/evaluators",
    "https://arize.com/docs/ax/evaluate/evaluators/llm-as-a-judge",
    "https://arize.com/docs/ax/evaluate/evaluators/code-evaluations",
    "https://arize.com/docs/ax/evaluate/evaluators/trace-and-session-evals/span-level-evals",
    "https://arize.com/docs/ax/evaluate/evaluators/trace-and-session-evals/trace-level-evaluations",
    "https://arize.com/docs/ax/evaluate/evaluators/trace-and-session-evals/session-level-evaluations",
    "https://arize.com/docs/ax/evaluate/evaluators/retrieval-evaluation",

    # Evaluate - Online & Offline Evals
    "https://arize.com/docs/ax/evaluate/online-evals",
    "https://arize.com/docs/ax/evaluate/online-evals/setting-up-online-evals",
    "https://arize.com/docs/ax/evaluate/online-evals/log-evals-to-traces",
    "https://arize.com/docs/ax/evaluate/offline-evals",

    # Evaluate - Human Annotations
    "https://arize.com/docs/ax/evaluate/human-annotations",
    "https://arize.com/docs/ax/evaluate/annotation-queues",

    # Observe - Tracing
    "https://arize.com/docs/ax/observe/tracing",
    "https://arize.com/docs/ax/observe/tracing/setup",
    "https://arize.com/docs/ax/observe/tracing/setup/integrations",
    "https://arize.com/docs/ax/observe/tracing/setup/manual-instrumentation",
    "https://arize.com/docs/ax/observe/tracing/configure",
    "https://arize.com/docs/ax/observe/tracing/configure/input",
    "https://arize.com/docs/ax/observe/tracing/configure/evals-on-traces",
    "https://arize.com/docs/ax/observe/tracing/configure/instrumenting-prompt-templates-and-prompt-variables",
    "https://arize.com/docs/ax/observe/tracing/configure/add-attributes-metadata-and-tags",
    "https://arize.com/docs/ax/observe/tracing/configure/add-events-exceptions-and-status-to-spans",
    "https://arize.com/docs/ax/observe/tracing/configure/add-cost-tracking",
    "https://arize.com/docs/ax/observe/tracing/configure/logging-latent-metadata",
    "https://arize.com/docs/ax/observe/tracing/configure/masking-span-attributes",
    "https://arize.com/docs/ax/observe/tracing/configure/redact-sensitive-data-from-traces",
    "https://arize.com/docs/ax/observe/tracing/configure/customize-auto-instrumentation",
    "https://arize.com/docs/ax/observe/tracing/configure/batch-vs-simple-span-processor",
    "https://arize.com/docs/ax/observe/tracing/configure/otel-collector-deployment-patterns",
    "https://arize.com/docs/ax/observe/tracing/configure/advanced-tracing-otel-examples",
    "https://arize.com/docs/ax/observe/tracing/view-and-manage-traces",
    "https://arize.com/docs/ax/observe/tracing/saved-views",
    "https://arize.com/docs/ax/observe/tracing/spans",
    "https://arize.com/docs/ax/observe/tracing/sessions-and-users",
    "https://arize.com/docs/ax/observe/tracing/agents",

    # Observe - Projects, Dashboards & Monitoring
    "https://arize.com/docs/ax/observe/projects",
    "https://arize.com/docs/ax/observe/projects/custom-metrics-api",
    "https://arize.com/docs/ax/observe/projects/custom-metrics-api/custom-metric-syntax",
    "https://arize.com/docs/ax/observe/projects/custom-metrics-api/custom-metric-syntax/conditionals-and-filters",
    "https://arize.com/docs/ax/observe/projects/custom-metrics-api/custom-metric-examples",
    "https://arize.com/docs/ax/observe/dashboards",
    "https://arize.com/docs/ax/observe/dashboards/widgets",
    "https://arize.com/docs/ax/observe/dashboards/token-counting",
    "https://arize.com/docs/ax/observe/dashboards/dashboard-widget-creation",
    "https://arize.com/docs/ax/observe/production-monitoring",
    "https://arize.com/docs/ax/observe/production-monitoring/configure-monitors",

    # Integrations - Overview & LLM Providers
    "https://arize.com/docs/ax/integrations",
    "https://arize.com/docs/ax/integrations/llm-providers/openai",
    "https://arize.com/docs/ax/integrations/llm-providers/anthropic",
    "https://arize.com/docs/ax/integrations/llm-providers/google-gen-ai",
    "https://arize.com/docs/ax/integrations/llm-providers/amazon-bedrock",
    "https://arize.com/docs/ax/integrations/llm-providers/vertexai",
    "https://arize.com/docs/ax/integrations/llm-providers/mistralai",
    "https://arize.com/docs/ax/integrations/llm-providers/groq",
    "https://arize.com/docs/ax/integrations/llm-providers/openrouter",
    "https://arize.com/docs/ax/integrations/llm-providers/litellm",
    "https://arize.com/docs/ax/integrations/llm-providers/llama",

    # Integrations - Python Agent Frameworks
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/langchain",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/langgraph",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/llamaindex",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/autogen",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/crewai",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/dspy",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/haystack",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/instructor",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/guardrails-ai",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/pydantic",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/semantic-kernel",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/together-ai",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/portkey",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/google-adk",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/agno",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/beeai",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/hugging-face-smolagents",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/model-context-protocol",
    "https://arize.com/docs/ax/integrations/python-agent-frameworks/aws-strands",

    # Integrations - TS/JS
    "https://arize.com/docs/ax/integrations/ts-js-agent-frameworks/langchain",
    "https://arize.com/docs/ax/integrations/ts-js-agent-frameworks/mastra",
    "https://arize.com/docs/ax/integrations/ts-js-agent-frameworks/vercel",
    "https://arize.com/docs/ax/integrations/ts-js-agent-frameworks/beeai",

    # Integrations - Java
    "https://arize.com/docs/ax/integrations/java/langchain4j",
    "https://arize.com/docs/ax/integrations/java/spring-ai",
    "https://arize.com/docs/ax/integrations/java/arconia",

    # Integrations - Platforms & OpenTelemetry
    "https://arize.com/docs/ax/integrations/platforms/langflow",
    "https://arize.com/docs/ax/integrations/platforms/flowise",
    "https://arize.com/docs/ax/integrations/platforms/dify",
    "https://arize.com/docs/ax/integrations/platforms/prompt-flow",
    "https://arize.com/docs/ax/integrations/opentelemetry/overview",
    "https://arize.com/docs/ax/integrations/opentelemetry/opentelemetry-arize-otel",
    "https://arize.com/docs/ax/integrations/opentelemetry/openlit",
    "https://arize.com/docs/ax/integrations/opentelemetry/openllmetry",
    "https://arize.com/docs/ax/integrations/opentelemetry/traceloop-sdk",

    # Integrations - Evaluation & Vector Databases
    "https://arize.com/docs/ax/integrations/evaluation-integrations/ragas",
    "https://arize.com/docs/ax/integrations/evaluation-integrations/microsoft",
    "https://arize.com/docs/ax/integrations/vector-databases",

    # Evaluate - Evaluation Concepts
    "https://arize.com/docs/ax/evaluate/evaluation-concepts/agent-evaluation",

    # API Reference
    "https://arize.com/docs/ax/rest-reference",
    "https://arize.com/docs/ax/rest-reference/download-openapi-spec",
    "https://arize.com/docs/ax/graphql-reference",
    "https://arize.com/docs/ax/graphql-reference/overview/getting-started-with-graphql",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql/forming-calls",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql/using-global-node-ids",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql/querying-nested-data",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql/notebook-examples",
    "https://arize.com/docs/ax/graphql-reference/overview/how-to-use-graphql/mutations",
    "https://arize.com/docs/ax/graphql-reference/overview/resource-limitations",
    "https://arize.com/docs/ax/graphql-reference/apis/admin-api",
    "https://arize.com/docs/ax/graphql-reference/apis/annotations-api",
    "https://arize.com/docs/ax/graphql-reference/apis/custom-metrics-api",
    "https://arize.com/docs/ax/graphql-reference/apis/dashboards-api",
    "https://arize.com/docs/ax/graphql-reference/apis/file-importer-api",
    "https://arize.com/docs/ax/graphql-reference/apis/metrics-api",
    "https://arize.com/docs/ax/graphql-reference/apis/models-api",
    "https://arize.com/docs/ax/graphql-reference/apis/monitors-api",
    "https://arize.com/docs/ax/graphql-reference/apis/online-tasks-api",
    "https://arize.com/docs/ax/graphql-reference/apis/table-importer-api",

    # Security & Settings
    "https://arize.com/docs/ax/security-and-settings/api-keys",
    "https://arize.com/docs/ax/security-and-settings/service-keys",
    "https://arize.com/docs/ax/security-and-settings/llm-security/guardrails",
    "https://arize.com/docs/ax/security-and-settings/llm-security/llm-red-teaming",
    "https://arize.com/docs/ax/security-and-settings/whitelisting",
    "https://arize.com/docs/ax/security-and-settings/arize-private-connect",
    "https://arize.com/docs/ax/security-and-settings/sso-and-rbac",
    "https://arize.com/docs/ax/security-and-settings/sso-and-rbac/saml-configuration",
    "https://arize.com/docs/ax/security-and-settings/sso-and-rbac/setting-up-sso-with-okta",
    "https://arize.com/docs/ax/security-and-settings/compliance",
    "https://arize.com/docs/ax/security-and-settings/compliance/arize-audit-log",
    "https://arize.com/docs/ax/security-and-settings/compliance/delete-traces-with-sensitive-data",
    "https://arize.com/docs/ax/security-and-settings/cost-tracking",
    "https://arize.com/docs/ax/security-and-settings/data-fabric",
    "https://arize.com/docs/ax/security-and-settings/tags",
    "https://arize.com/docs/ax/security-and-settings/integrations-playground/openai",
    "https://arize.com/docs/ax/security-and-settings/integrations-playground/azure-openai",
    "https://arize.com/docs/ax/security-and-settings/integrations-playground/vertexai",
    "https://arize.com/docs/ax/security-and-settings/integrations-playground/aws-bedrock",
    "https://arize.com/docs/ax/security-and-settings/integrations-playground/custom-llm-models",
    "https://arize.com/docs/ax/security-and-settings/send-traces-from-phoenix-greater-than-arize",

    # Self-Hosting
    "https://arize.com/docs/ax/selfhosting",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-overview",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/installation-on-aws",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/installation-on-azure",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/installation-on-gcp",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/installation-on-openshift",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/configuring-ingress-endpoints",
    "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/configuring-saml",
    "https://arize.com/docs/ax/selfhosting/on-premise-integrations",
    "https://arize.com/docs/ax/selfhosting/on-premise-sdk-usage",

    # Machine Learning
    "https://arize.com/docs/ax/machine-learning/machine-learning",
    "https://arize.com/docs/ax/machine-learning/machine-learning/quickstart",
    "https://arize.com/docs/ax/machine-learning/machine-learning/concepts-ml",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/upload-data-to-arize",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/monitors",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/drift-tracing",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/performance-tracing",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/explainability",
    "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/custom-metrics-api",
    "https://arize.com/docs/ax/machine-learning/machine-learning/use-cases-ml",
    "https://arize.com/docs/ax/machine-learning/machine-learning/integrations-ml",
    "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml",
    "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/python-sdk",
    "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/java-sdk",
    "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/r-sdk",
    "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/rest-api",
    "https://arize.com/docs/ax/machine-learning/computer-vision",

    # Cookbooks
    "https://arize.com/docs/ax/cookbooks",
    "https://arize.com/docs/ax/cookbooks/agent-workflow-patterns",
    "https://arize.com/docs/ax/cookbooks/agents/tracing-and-evaluating-agents",
    "https://arize.com/docs/ax/cookbooks/agents/arize-+-mosaic-ai-agent-framework",
    "https://arize.com/docs/ax/cookbooks/agents/evaluating-agentic-rag-using-arize-and-couchbase",
    "https://arize.com/docs/ax/cookbooks/agents/evaluating-and-improving-ai-agents-at-scale-with-microsoft-foundry",
    "https://arize.com/docs/ax/cookbooks/agents/foundry-red-team",
    "https://arize.com/docs/ax/cookbooks/agents/openai-agents-cookbook",
    "https://arize.com/docs/ax/cookbooks/agents/ragas-agents-cookbook",
    "https://arize.com/docs/ax/cookbooks/agents/trace-evaluate-browser-use-agent-with-l-lama4",
    "https://arize.com/docs/ax/cookbooks/agents/tracing-a-langgraph-application-with-agent-engine-in-vertex-ai",
    "https://arize.com/docs/ax/cookbooks/agents/tracing-a-routing-agent",
    "https://arize.com/docs/ax/cookbooks/agents/tracing-a2a-agent",
    "https://arize.com/docs/ax/cookbooks/evaluation/evaluation",
    "https://arize.com/docs/ax/cookbooks/evaluation/evaluating-rag",
    "https://arize.com/docs/ax/cookbooks/evaluation/gemini-audio-evals",
    "https://arize.com/docs/ax/cookbooks/evaluation/llamaindex-evals",
    "https://arize.com/docs/ax/cookbooks/evaluation/session-level-evaluations-for-an-ai-tutor",
    "https://arize.com/docs/ax/cookbooks/evaluation/trace-level-evaluations-for-a-recommendation-agent",
    "https://arize.com/docs/ax/cookbooks/evaluation/tracing-and-evaluating-audio",
    "https://arize.com/docs/ax/cookbooks/experiments/model-comparison-for-an-email-text-extraction-service",
    "https://arize.com/docs/ax/cookbooks/experiments/summarization",
    "https://arize.com/docs/ax/cookbooks/experiments/text2sql",
    "https://arize.com/docs/ax/cookbooks/prompt-learning/optimizing-your-eval-prompts",
    "https://arize.com/docs/ax/cookbooks/prompt-learning/improving-structured-output-generation-with-prompt-learning",
    "https://arize.com/docs/ax/cookbooks/prompt-learning/optimizing-coding-agent-prompts-for-execution",
    "https://arize.com/docs/ax/cookbooks/prompt-learning/optimizing-coding-agent-prompts-for-planning",
    "https://arize.com/docs/ax/cookbooks/ai-engineering-workflows/guardrails",
    "https://arize.com/docs/ax/cookbooks/human-in-the-loop-workflows-annotations/creating-a-custom-llm-evaluator-with-a-benchmark-dataset",
    "https://arize.com/docs/ax/cookbooks/tracing-integrations",
]

# Also include the SDK/API client pages that are part of the AX docs ecosystem
SDK_URLS = [
    "https://arize.com/docs/api-clients/python/overview",
    "https://arize.com/docs/api-clients/python/version-8/overview",
    "https://arize.com/docs/api-clients/python/version-8/tracing",
    "https://arize.com/docs/api-clients/python/version-8/embeddings",
    "https://arize.com/docs/api-clients/python/version-8/client-resources/datasets",
    "https://arize.com/docs/api-clients/python/version-8/client-resources/experiments",
    "https://arize.com/docs/api-clients/python/version-8/client-resources/projects",
    "https://arize.com/docs/api-clients/python/version-8/client-resources/spans",
    "https://arize.com/docs/api-clients/python/version-8/client-resources/ml-models",
    "https://arize.com/docs/api-clients/python/version-8/migration/index",
    "https://arize.com/docs/api-clients/python/version-8/migration/datasets-client",
    "https://arize.com/docs/api-clients/python/version-8/migration/experiments-client",
    "https://arize.com/docs/api-clients/python/version-8/migration/exporter-client",
    "https://arize.com/docs/api-clients/python/version-8/migration/pandas-client",
    "https://arize.com/docs/api-clients/python/version-8/migration/stream-client",
    "https://arize.com/docs/api-clients/python/version-8/tutorial/get-started-tracing-with-arize-sdk",
    "https://arize.com/docs/api-clients/python/version-8/tutorial/get-started-datasets-experiments-with-arize-sdk",
    "https://arize.com/docs/api-clients/python/version-8/tutorial/get-started-evaluations-with-arize-sdk",
    "https://arize.com/docs/api-clients/typescript/version-1/overview",
    "https://arize.com/docs/api-clients/typescript/version-1/client-resources/datasets",
    "https://arize.com/docs/api-clients/typescript/version-1/client-resources/experiments",
    "https://arize.com/docs/api-clients/typescript/version-1/client-resources/projects",
]

ALL_URLS = URLS + SDK_URLS

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

session = requests.Session()
session.headers.update(HEADERS)


def url_to_filepath(url):
    """Convert a URL to a local file path."""
    # Remove the base and get the path part
    path = url.replace("https://arize.com/docs/", "")
    if not path or path == "ax":
        path = "ax/index"

    # Clean up trailing slashes
    path = path.rstrip("/")

    # Create the file path
    filepath = os.path.join(BASE_DIR, path + ".md")
    return filepath


def extract_content(html, url):
    """Extract main content from the HTML page and convert to markdown."""
    soup = BeautifulSoup(html, "html.parser")

    # Get the page title
    title = ""
    title_tag = soup.find("h1")
    if title_tag:
        title = title_tag.get_text(strip=True)
    elif soup.find("title"):
        title = soup.find("title").get_text(strip=True)

    # Try to find main content area (Mintlify docs structure)
    content = None

    # Look for common Mintlify content selectors
    selectors = [
        {"id": "content"},
        {"class_": "prose"},
        {"role": "main"},
        {"class_": "markdown"},
        {"id": "main-content"},
        "article",
        "main",
    ]

    for sel in selectors:
        if isinstance(sel, str):
            content = soup.find(sel)
        else:
            content = soup.find(**sel)
        if content:
            break

    if not content:
        # Fallback: find the largest div with text
        divs = soup.find_all("div")
        max_text = 0
        for div in divs:
            text_len = len(div.get_text(strip=True))
            if text_len > max_text:
                max_text = text_len
                content = div

    if not content:
        content = soup.find("body")

    if not content:
        return None

    # Remove navigation, sidebars, footers, etc.
    for tag in content.find_all(["nav", "footer", "header", "script", "style", "noscript"]):
        tag.decompose()

    # Remove elements that are typically navigation/sidebar
    for cls in ["sidebar", "nav", "footer", "header", "menu", "toc", "breadcrumb"]:
        for el in content.find_all(class_=re.compile(cls, re.I)):
            el.decompose()

    # Convert to markdown
    md = markdownify.markdownify(
        str(content),
        heading_style="ATX",
        code_language_callback=lambda el: el.get("class", [""])[0].replace("language-", "") if el.get("class") else "",
        strip=["img"],  # Strip images since we can't download them easily
    )

    # Clean up the markdown
    # Remove excessive blank lines
    md = re.sub(r"\n{4,}", "\n\n\n", md)
    # Remove trailing whitespace on each line
    md = "\n".join(line.rstrip() for line in md.split("\n"))

    # Add front matter
    front_matter = f"---\ntitle: \"{title}\"\nsource: \"{url}\"\n---\n\n"

    return front_matter + md


def scrape_page(url):
    """Fetch and convert a single page."""
    try:
        resp = session.get(url, timeout=30)
        resp.raise_for_status()
        return extract_content(resp.text, url)
    except requests.RequestException as e:
        print(f"  ERROR fetching {url}: {e}")
        return None


def main():
    total = len(ALL_URLS)
    success = 0
    failed = 0
    skipped = 0

    print(f"Scraping {total} pages from Arize AX docs...")
    print(f"Output directory: {BASE_DIR}")
    print()

    for i, url in enumerate(ALL_URLS, 1):
        filepath = url_to_filepath(url)

        # Create directories if needed
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        print(f"[{i}/{total}] {url}")

        content = scrape_page(url)

        if content and len(content.strip()) > 100:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"  -> Saved: {filepath}")
            success += 1
        elif content:
            print(f"  -> SKIPPED (content too short, likely empty page)")
            skipped += 1
        else:
            print(f"  -> FAILED")
            failed += 1

        # Be polite - don't hammer the server
        time.sleep(0.5)

    print()
    print(f"Done! Results:")
    print(f"  Success: {success}")
    print(f"  Failed:  {failed}")
    print(f"  Skipped: {skipped}")
    print(f"  Total:   {total}")


if __name__ == "__main__":
    main()
