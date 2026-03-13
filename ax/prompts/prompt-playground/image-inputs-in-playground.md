---
title: "Use image inputs"
source: "https://arize.com/docs/ax/prompts/prompt-playground/image-inputs-in-playground"
---

# [​](#overview) Overview

The Prompt Playground supports **image inputs** for working with **multi-modal models**, like **GPT-4o**. This feature allows you to iterate on tasks such as **image caption generation**, **visual QA**, and more.
You can pass images into your prompts by uploading image URLs as variables. These are used as inputs in your LLM calls—perfect for experimenting with visual content alongside text.

# [​](#adding-image-inputs) Adding Image Inputs

## [​](#1-open-the-prompt-playground) 1. Open the Prompt Playground

Navigate to **Prompt Playground** from the sidebar. Select a multi-modal model (e.g., `gpt-4o`) from the dropdown.

## [​](#2-add-an-image-input-variable) 2. Add an Image Input Variable

Give your image variable a **name** (e.g., `image`) within the prompt.

## [​](#3-upload-an-image-url) 3. Upload an Image URL

In the **Input Variables** section, paste a supported **image URL** into the input field ([supported formats](#supported-image-formats)).

* Example: `https://example.com/images/hotel.jpg`

You should see the image render automatically next to the variable field.

## [​](#4-view-results) 4. View Results

Run your prompt. The playground will display:

* The **image input**
* The **LLM-generated output**

# [​](#creating-image-datasets-and-using-them-in-the-playground) Creating Image Datasets and Using Them in the Playground

## [​](#method-1-csv-upload) **Method 1: CSV Upload**

1. **Prepare images** → Upload to accessible URLs
2. **Create CSV** → Include image URLs and variables
3. **Upload to Arize** → Use “Create via CSV” in Datasets
4. **Map columns** → Set image URL column as image variable
5. **Use in Playground** → Reference images with `{{variable_name}}`

## [​](#method-2-from-traces) **Method 2: From Traces**

1. **Existing traces** → Must contain image URLs in input/output/attributes
2. **Create dataset** → Use trace-to-dataset functionality
3. **Auto-mapping** → Image URLs extracted as variables
4. **Use in Playground** → Same as CSV method

## [​](#supported-image-formats) Supported Image Formats

* JPG/JPEG ✅
* PNG ✅
* GIF ✅
* SVG ✅
* WebP ✅

## [​](#url-types-supported) URL Types Supported

* **Web URLs**: `https://example.com/image.jpg`
* **Cloud Storage**: `gs://bucket/image.png`, `s3://bucket/image.jpg`
* **Data URLs**: `data:image/png;base64,iVBORw0K...`