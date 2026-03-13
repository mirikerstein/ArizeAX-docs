---
title: "Get Started"
source: "https://arize.com/docs/ax/quickstarts"
---

Arize AX is a unified AI engineering platform that supports every stage of your LLM or agent application lifecycle — from prompt design and tracing to evaluation, experimentation, and production monitoring.

## [​](#-development) 🧪 Development

During development, AX provides interactive tools for **prompt iteration**, **end-to-end tracing**, **experiments**, and **evaluations:** everything you need to build with confidence.

* [**Tracing**](/docs/ax/observe/tracing)**:** Capture and visualize your model and agent flows.
* [**Prompt Engineering**](/docs/ax/prompts/prompt-playground)**:** Experiment with prompts in real time and manage them via the Prompt Hub.
* [**Experiments**](/docs/ax/develop/datasets-and-experiments) **&** [**Datasets**](/docs/ax/develop/datasets)**:** Run controlled tests to compare models, prompts, or configurations.
* [**Evaluation**](/docs/ax/evaluate/evaluators)**:** Measure and validate model outputs with automated or human evaluation.

## [​](#-testing-&-staging) 🧩 Testing & Staging

In your staging environment, AX lets you benchmark changes safely before deployment.

* Iterate on models and prompts.
* Run evaluations on curated datasets.
* Review trace logs and validate performance improvements.

## [​](#-production) 🚀 Production

Once live, AX provides observability, monitoring, and reliability at scale.

* Monitor latency, correctness, and token usage.
* Run continuous evaluations and receive alerts for regressions.
* Manage prompt versions, guardrails, and production-grade tracing.

---

# [​](#using-arize-ax-for-the-first-time) **Using Arize AX for the first time?**

Follow these quick steps to sign up for your free product account.

## [​](#1-create-a-free-account-&-log-into-the-platform) 1. Create a free account & Log into the Platform

Navigate to the [Get Started Page](https://app.arize.com/auth/join) & fill out the cells with your information. After pressing sign up, you will be asked to verify your email via a confirmation in your inbox & set your password.
Using the same credentials you have just set, [log in](https://app.arize.com/auth/login?redirect_uri=/) to the platform & you should now be in Arize AX!

## [​](#2-get-your-space-id-&-api-key-&-endpoint) 2. Get your Space ID & API Key & Endpoint

When connecting to your instance via code, you’ll to set you API Key & Space ID. For both of these, navigate to the Settings page on the bottom of the left navigation bar, and go to the API Keys Page.
Here you will find your **Space ID** in the “Current SpaceID” box & you can set it in your code: `ARIZE_SPACE_ID = "<insert your space id>"`
To create an **API Key:**

* click ’+ New API Key’ button in the right corner
* enter any name for the key
* set your key type to either User Key or Service Key (meant for autonomous services)

Once you have created your key, save the information somewhere safe & you can set it in your code as: `ARIZE_API_KEY = "<insert key value here>"`
To set your **Endpoint:** there are a couple different endpoints you can set. The default being `Endpoint.ARIZE`.;

* If you are located in the European Union, ensure to set your endpoint to Endpoint.ARIZE\_EUROPE
* For custom endpoints, default to use is `GRPCSpanExporter`. To use `HTTPSpanExporter` instead, ensure to set endpoint to “<https://my-custom-endpoint>”

For more information, [read more about endpoints here](/docs/ax/integrations/opentelemetry/opentelemetry-arize-otel#arize-grpc--https-endpoints).
**To start exploring the product, Select a quickstart below!**

[## Set Up Tracing](/docs/ax/quickstarts/quickstart-tracing)[## Write your First Eval](/docs/ax/quickstarts/quickstart-write-first-eval)[## Run your First Experiment](/docs/ax/quickstarts/quickstart-run-first-experiment)[## Try out the Prompt Playground](/docs/ax/quickstarts/quickstart-prompt-playground)