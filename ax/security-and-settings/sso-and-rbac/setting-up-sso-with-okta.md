---
title: "Setting Up SSO with Okta"
source: "https://arize.com/docs/ax/security-and-settings/sso-and-rbac/setting-up-sso-with-okta"
---

# [​](#prerequisites) Prerequisites

* Admin access to your Okta instance
* Be ready to share one of the following:
  + A metadata URL
  + A metadata.xml file

# [​](#setting-up-arize-sso-in-okta-saml-2-0) Setting up Arize SSO in Okta (SAML 2.0)

To configure Single Sign-On for Arize in Okta, follow these steps:

### [​](#1-create-a-new-saml-2-0-app-in-okta) 1. **Create a New SAML 2.0 App in Okta**

* In the Okta Admin Console, go to `Applications > Applications > Create App Integration`
* Select `SAML 2.0` as the sign-in method

### [​](#2-enter-arize-saml-settings) 2. **Enter Arize SAML Settings**

Configure Okta with the following information about the Arize Service.

* US Client
* EU Client

* SSO URL / ACS (Assertion Consumer Service) : `https://app.arize.com/auth/v2/saml`
* URI / EntityID: `https://app.arize.com`
* UserName / NameID format: `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress`

If needed for your Identity Provider, Arize SAML metadata.xml can be downloaded from `https://app.arize.com/auth/v2/saml/metadata`

* SSO URL / ACS (Assertion Consumer Service): `https://app.eu-west-1a.arize.com/auth/v2/saml`
* URI / EntityID: `https://app.eu-west-1a.arize.com/`
* UserName / NameID format: `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress`

If needed for your Identity Provider, Arize SAML metadata.xml can be downloaded from `https://app.eu-west-1a.arize.com/auth/v2/saml/metadata`

### [​](#3-arize-saml-configuration) 3. **Arize SAML Configuration**

Map user attributes as needed and provision the Arize side as shown in the [SAML Configuration](/docs/ax/security-and-settings/sso-and-rbac/saml-configuration) guide.
[## SAML Configuration](/docs/ax/security-and-settings/sso-and-rbac/saml-configuration)