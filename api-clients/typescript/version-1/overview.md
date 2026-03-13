---
title: "TypeScript SDK v1"
source: "https://arize.com/docs/api-clients/typescript/version-1/overview"
---

## [​](#installation) Installation

This package is currently pre-release. Install the latest release candidate:


```shiki
npm install @arizeai/ax-client
```

## [​](#configuration) Configuration

Authenticate using API keys obtained from the Arize Platform. The API key is required for all operations and can be provided as a parameter or via environment variable. The base URL is also configurable via parameter or environment variable.
Refer to the [API Hosts and Regions documention](https://arize.com/docs/ax/rest-reference#api-hosts-&-regions) for base url configuration, which is defaulted to the global environment.

* In Code
* Environment Variables


```shiki
import { createClient } from "@arizeai/ax-client";

const client = createClient({
  baseUrl: "xxxxxx",
  apiKey: "xxxxxx",
});
```


```shiki
export ARIZE_API_KEY = "your_api_key"
export ARIZE_BASE_URL = "your_base_url"
```