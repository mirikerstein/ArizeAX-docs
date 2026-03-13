---
title: "Create a Prompt"
source: "https://arize.com/docs/ax/prompts/prompt-hub/create-a-prompt"
---

To create a prompt, visit Prompt Hub, click **+ New Prompt.** This will take you to the Prompt Playground, where you can define and save your prompt.

[](https://storage.googleapis.com/arize-phoenix-assets/assets/images/create_prompt.mp4)

1. **LLM Provider:** Pick the LLM you want to use for this prompt.
2. **Prompt Messages:** Add any system, user, or assistant messages to your prompt. For more info on what prompt messages are, you can read this [guide](https://www.prompthub.us/blog/the-difference-between-system-messages-and-user-messages-in-prompt-engineering).
3. **Function calling:** Any function/tools you want the LLM to be aware of should be added here.

Function descriptions must be passed in JSON format. In order to add multiple functions, simply add another entry to the JSON list with proper attributes.

4. **Invocation Parameters:** Different LLM providers have different invocation hyperparameters, that affect the LLMs output. You can attach these to your prompts.
5. **Save Prompt:** In order to create your prompt and store it in the Prompt Hub, you MUST save it with this button. Save it under a chosen name and description, with tags if you like.
6. **Alyx:** Use our assistant to create prompts for you.

After saving your prompt, you can view it in the Prompt Hub.
You can also edit, add, or delete any of the settings we configured by clicking **Edit in Prompt Playground.** Just make sure to save your prompt once you edit it.