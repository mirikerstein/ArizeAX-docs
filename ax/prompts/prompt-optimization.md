---
title: "Prompt Optimization"
source: "https://arize.com/docs/ax/prompts/prompt-optimization"
---

Arize AX offers multiple ways to optimize your prompts for better LLM performance.

## [​](#what-is-prompt-optimization) What Is Prompt Optimization?

Prompt Optimization allows you to automatically improve upon your LLM applications through your LLM prompts. At Arize, the primary way we do data-driven prompt optimization is Prompt Learning.
Prompt learning is an iterative approach to optimizing LLM prompts by using feedback from evaluations to systematically improve prompt performance. Instead of manually tweaking prompts through trial and error, the SDK automates this process.
The prompt learning process follows this workflow:


```shiki
Initial Prompt → Generate Outputs → Evaluate Results → Optimize Prompt → Repeat
```

1. **Initial Prompt**: Start with a baseline prompt that defines your task
2. **Generate Outputs**: Use the prompt to generate responses on your dataset
3. **Evaluate Results**: Run evaluators to assess output quality
4. **Optimize Prompt**: Use feedback to generate an improved prompt
5. **Iterate**: Repeat until performance meets your criteria

Prompt Learning uses **meta-prompting,** where an LLM analyzes the original prompt, evaluation feedback, and examples to generate an optimized version that better aligns with your evaluation criteria.

## [​](#why-optimize-your-prompts) Why Optimize Your Prompts?

Modern LLMs are already highly capable — but how you guide them matters just as much as the model itself. A strong prompt can dramatically boost reasoning, consistency, and accuracy without retraining. Even top systems like Claude Sonnet 3-7 rely on massive, hand-tuned prompts (about 24k tokens) to define their reliability and depth.
Most teams can’t afford that level of manual engineering — which is why **data-driven prompt optimization** is so powerful. By using evaluations, natural language feedback, and production traces, prompts can be refined automatically based on real performance data. In our tests, this approach improved coding accuracy on SWE-Bench by 10–15% and reasoning scores on Big Bench Hard by up to 10%. Prompt optimization lets every team shape LLM behavior with the same rigor as top AI labs — but through automation and data, not guesswork.

## [​](#why-use-arize-prompt-learning-for-prompt-optimization) Why Use Arize Prompt Learning for Prompt Optimization?

* **Strong Results:** Proven improvements for agents across key benchmarks like [**SWE-Bench** **for Claude Code**](https://arize.com/blog/claude-md-best-practices-learned-from-optimizing-claude-code-with-prompt-learning/) and [**HotPotQA**](https://arize.com/blog/gepa-vs-prompt-learning-benchmarking-different-prompt-optimization-approaches/).
* **No-Code or SDK:** Optimize prompts through the [**UI**](/docs/ax/prompts/prompt-optimization/prompt-learning) or directly via the [**Prompt Learning SDK**](/docs/ax/prompts/prompt-optimization/prompt-learning-sdk) - same optimization engine, flexible workflows.
* **Version Control:** All optimized prompts are [**automatically versioned** in the Prompt Hub](/docs/ax/prompts/prompt-hub/version-control) for easy rollback, comparison, and tracking.
* **Experimentation:** Run [side-by-side experiments](/docs/ax/prompts/prompt-playground/compare-prompts-side-by-side) on optimized prompt versions in the Prompt Playground to identify the highest-performing configurations.
* **Tutorials & Cookbooks:** Explore [**hands-on tutorials**](/docs/ax/cookbooks/prompt-learning/optimizing-coding-agent-prompts-for-execution) that walk you through real examples of optimizing prompts using Prompt Learning.

## [​](#prompt-optimization-methods-in-arize-ax) Prompt Optimization Methods in Arize AX

### [​](#prompt-learning-via-ui) Prompt Learning via UI

* Create and manage **Prompt Optimization tasks** directly in the Arize interface - no code required.
* Run feedback-driven optimization loops, compare prompt versions side-by-side, and promote the best one to production in just a few clicks.

[Learn more about Prompt Learning via UI →](/docs/ax/prompts/prompt-optimization/prompt-learning)

### [​](#prompt-learning-via-sdk) Prompt Learning via SDK

* Automate prompt optimization programmatically using the **Prompt Learning SDK**, which iteratively refines prompts based on evaluation feedback and annotations.
* Supports advanced features, like built-in systems to run evaluators, and more flexibility to run multiple loops or define train/test splits

[Learn more about Prompt Learning via SDK →](/docs/ax/prompts/prompt-optimization/prompt-learning-sdk)

### [​](#ai-powered-prompt-builder-copilot) AI-Powered Prompt Builder (Copilot)

* Collaborate with **Alyx**, your conversational copilot, to refine prompts for clarity, tone, or factuality using natural language guidance.
* Simply describe your goal - for example, *“Optimize my prompt to reduce verbosity”* - and Alyx will generate an improved version instantly.

[Learn more about AI-Powered Prompt Builder →](/docs/ax/prompts/prompt-optimization/ai-powered-prompt-builder)