---
title: "Labeling Queues"
source: "https://arize.com/docs/ax/evaluate/annotation-queues"
---

Sometimes human annotations are needed to capture details that automated evaluations might overlook. **Labeling queues** make this possible by letting subject matter experts or third-party annotators review and score data against criteria you define. You can then use these human insights to build golden datasets for fine-tuning or to uncover where human and LLM evaluations diverge.

## [​](#when-to-use-a-labelling-queue) When to use a Labelling Queue?

* Use a labeling queue when you want a structured review mode where subject matter experts can provide feedback **without needing direct access to your latest experiments or traces**.
* Labeling queues let you **curate and manage an ongoing queue of data for annotation**, ensuring consistent feedback.

## [​](#inviting-an-annotator) Inviting an Annotator

In the settings page, you can invite your annotators by adding them as users with the account role as Annotator. They will receive an email to be added to your space and set their password.

Note: you can assign **annotators** OR **members** in your space to a labeling queue. Annotators will see a restricted view of the platform.

## [​](#creating-a-labeling-queue) Creating a Labeling Queue

Once you’ve created a dataset of traces to evaluate, you can set up a labeling queue under the **Labeling Queues** tab and assign it to your annotation team.
When creating the queue, you can define detailed instructions, select the appropriate annotation configs, choose the assignment method, and specify which team members should receive the task.

The columns that annotators label will appear on datasets as name spaced `annotation`columns (i.e. `annotation.hallucination`). The latest annotation value for a specific row will be namespaced with `latest.userannotation,` which can be helpful to use for experiments if you have multiple annotators labeling a dataset.

## [​](#labeling-data-as-an-annotator) Labeling data as an annotator

[](https://storage.googleapis.com/arize-phoenix-assets/assets/images/annotator-labelling-queue.mp4)

Under the **Labeling Queues** tab, annotators see the labeling queues they have been assigned. This includes the data they need to annotate, along with the label or score they need to provide. Your datasets can contain text, images, and links.
Annotators can review each record and add their annotations directly within the interface. Progress for each labeling queue is tracked and displayed next to the assigned queue, making it easy to monitor completion.