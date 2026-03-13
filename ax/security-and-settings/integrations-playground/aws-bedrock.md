---
title: "AWS Bedrock"
source: "https://arize.com/docs/ax/security-and-settings/integrations-playground/aws-bedrock"
---

Add an AWS role to begin using Bedrock models in Arize.

Note: By adding this integration, your data may be sent to AWS or hosted model providers for certain actions within Arize (e.g., prompt playground) and your account may be billed for usage.

## [​](#select-aws-bedrock-integration) Select AWS Bedrock Integration

## [​](#create-an-aws-role-for-arize-to-assume) Create an AWS Role for Arize to Assume

Arize will assume the role you create to run InvokeModel commands against Bedrock models in your account. The following will create a “least privilege” role in your AWS account. It will also configure that role so that Arize can assume it.
Copy the permissions policy in ArizeCreate a permission policy in your AWS accountAdd the JSON from the Bedrock Integration form to your policyCreate a role with the Permissions policy you just createdChoose AWS account as the trusted entity type. If you set an external ID be sure to copy it and add it to the Bedrock integrations modal in Arize.Add the permissions policy you created aboveCreate your role then go in to edit the trusted entities JSONNavigate to the trust relationships tab for your new role. From there, copy the new role’s ARN and add it to the Bedrock integration modal in Arize.Copy the trusted entities policy from the Bedrock integration modal in ArizePaste the trusted entities policy into the JSON editor

## [​](#supported-models) Supported models

* anthropic.claude-v2
* anthropic.claude-3-sonnet
* anthropic.claude-3.5-sonnet
* anthropic.claude-3-haiku

Set the appropriate AWS region in the prompt playground. This is stored locally in the browser after being set.