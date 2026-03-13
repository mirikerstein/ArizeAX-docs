---
title: "API Keys"
source: "https://arize.com/docs/ax/security-and-settings/api-keys"
---

Arize supports user keys which are designed to work across the platform. Users can create multiple user keys and they have the same permissions as the user. Legacy keys (space-level API keys and user-level developer keys) will still function, but will be deprecated.
Example of User Keys:
If a user has admin access to Space A, and read-only access to Space B, the key reflects these permissions.

## [​](#create-a-key) Create a key

1. Go to **Space Settings → API Key**.
2. Click **Generate key**.
3. **Copy and save the key immediately.** For security, the full key is shown **only once** during creation.

> **Important:** Treat your key like a password—store it somewhere secure and rotate it regularly.

## [​](#where-you-can-use-it) Where you can use it

The same key now authenticates every Arize client and workflow:

* `pandas` logger
* Dataset uploads & validations
* Experiments
* Exports
* GraphQL & REST endpoints
* Anything supported by the **Arize SDK v7.40.1+**