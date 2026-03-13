---
title: "Configuring SAML"
source: "https://arize.com/docs/ax/selfhosting/info/on-premise-installation/configuring-saml"
---

To enable SAML integration, additional steps are required. First, configure the Identity Provider with the following information. Visit [Arize SSO & RBAC Configuration](/docs/ax/security-and-settings/sso-and-rbac) for more details.

| IDP Parameter | Example |
| --- | --- |
| SSO URL / ACS (Assertion Consumer Service) | `https://arize-app.<my-organization>.com/auth/v2/saml` |
| Audience URI / EntityID | `https://arize-app.<my-organization>.com` |
| UserName / NameID Format | `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress` |

Once the IDP is configured, proceed to setup the Arize portion. As of **Release 11.5.0**, SAML can be configured from the Arize UI under `Settings` -> `Account Settings` -> `SAML Configuration`.