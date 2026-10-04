---
title: SAML Attacks
description: >-
  SAML response inspection for signature references, assertion selection, audience, recipient, expiry, and replay.
icon: id-card
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# SAML Attacks

## SAML Attacks — Cheat Sheet

{% hint style="info" %}
**What are SAML Attacks?**

SAML federates authentication through XML assertions issued by an identity provider. Validation must cover both cryptographic signatures and the particular assertion the application consumes, along with its destination, audience, validity period, and request binding.
{% endhint %}

<details open>

<summary>Decode and Inspect</summary>

{% code title="Decode a POST-binding response locally" overflow="wrap" %}
```python
import base64
encoded = "BASE64_SAML_RESPONSE"
raw = base64.b64decode(encoded, validate=True)
print(raw.decode("utf-8"))
```
{% endcode %}

POST binding commonly carries Base64 XML. Do not run an unsafe XML parser on unknown documents.

{% code title="Recognize the consumed identity fields" overflow="wrap" %}
```xml
<saml:Subject xmlns:saml="urn:oasis:names:tc:SAML:2.0:assertion">
  <saml:NameID>account-a@example.com</saml:NameID>
</saml:Subject>
```
{% endcode %}

This fragment is not a complete signed assertion. Locate the field actually used for account mapping.

{% code title="Inspect signature references" overflow="wrap" %}
```xml
<ds:Reference xmlns:ds="http://www.w3.org/2000/09/xmldsig#" URI="#ASSERTION_ID"/>
```
{% endcode %}

The validated ID must uniquely identify the assertion consumed by the service provider.

{% code title="Inspect XML IDs without resolving entities" overflow="wrap" %}
```text
Response ID, Assertion ID, Signature Reference URI,
number of assertions, duplicate IDs, namespace-qualified element names
```
{% endcode %}

Duplicate IDs or multiple assertions require strict selection and validation, not an assumption that any signed node is acceptable.

</details>

<details open>

<summary>Semantic Validation</summary>

{% code title="Check audience and recipient binding" overflow="wrap" %}
```text
Audience = expected service-provider entity ID
Recipient = intended assertion-consumer endpoint
Destination = expected response destination
```
{% endcode %}

Use the configured values; these fields have different meanings.

{% code title="Check request correlation" overflow="wrap" %}
```text
Initiating AuthnRequest ID -> Response InResponseTo -> SubjectConfirmationData InResponseTo
```
{% endcode %}

Unsolicited SSO can be intentionally supported; assess its explicit policy rather than requiring request binding universally.

{% code title="Compare expired and future assertions" overflow="wrap" %}
```text
NotBefore, NotOnOrAfter, SubjectConfirmationData NotOnOrAfter
```
{% endcode %}

Small clock skew may be intentional. Clearly expired assertions should not create sessions.

{% code title="Replay a consumed test assertion" overflow="wrap" %}
```text
Complete SSO once -> submit identical response again -> check new session creation
```
{% endcode %}

Inspect replay protection by assertion ID and validity window, using a test account.

</details>
