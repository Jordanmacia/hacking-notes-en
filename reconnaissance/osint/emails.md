---
description: >-
  OSINT techniques for finding, validating, and correlating email addresses
  linked to a domain or organization during reconnaissance.
icon: envelope-open
---

# OSINT Email Enumeration

Email OSINT, helps identify valid addresses, naming patterns, employee accounts, exposed inboxes, and potential usernames for password spraying or phishing simulations.

## Location of email addresses:

{% hint style="info" %}
When conducting a security investigation or collection of information (OSINT), it is useful to locate email addresses associated with a specific domain. This can be essential for tasks such as identifying a company's employees or checking an organization's email address patterns. Here are some useful tools for this task:
{% endhint %}

### Hunter.io: <a href="#hunter.io" id="hunter.io"></a>

> [Hunter.io](https://hunter.io) is a widely used platform for searching email addresses related to a specific domain. By performing a domain search, Hunter.io provides:

* A list of emails associated with the domain.
* The sources where these addresses were found.
* The most common email address template used by the domain (for example: **firstname.lastname@domain.com**).

<figure><img src="../../.gitbook/assets/image (1084).png" alt=""><figcaption></figcaption></figure>

### Phonebook.cz:

> [Phonebook.cz](https://phonebook.cz) is another effective tool for finding email addresses associated with domains. Additionally, this tool can also identify leaked passwords from compromised databases, providing an additional layer of information for security investigations.

<figure><img src="../../.gitbook/assets/image (1085).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1086).png" alt=""><figcaption></figcaption></figure>

## Checking the Existence of Emails:

{% hint style="info" %}
It is important to confirm whether the collected email addresses are valid before using them in any action. Here are two useful tools for this verification:
{% endhint %}

### Email-checker:

> [Email-checker](https://email-checker.net) is a free online tool that checks the validity of an email address without having to send a message. This helps avoid unnecessary actions while confirming the authenticity of the data.

<figure><img src="../../.gitbook/assets/{E82E3791-A47A-452B-AA5A-0B97303A1E4D}.png" alt=""><figcaption></figcaption></figure>

### Hunter Verifier:

> In addition to searching for email addresses, Hunter.io also offers a verification feature. Hunter.io's **Email Verifier** tool is reliable for confirming whether an email address is valid and active. You can directly access this function via [Hunter Email Verifier](https://hunter.io/email-verifier).

<figure><img src="../../.gitbook/assets/image (1087).png" alt=""><figcaption></figcaption></figure>

## Creating temporary email addresses:

{% hint style="info" %}
In some cases, it is useful to have a temporary email address to receive information without compromising your personal data. Temporary emails are ideal for testing registrations, verifying accounts or performing other tasks where you prefer not to use your real addresses.
{% endhint %}

### **Temp-Mail:**

> [Temp-Mail](https://temp-mail.org) is a free platform that generates temporary email addresses instantly. With a temporary email, you can receive messages without worrying about spam or privacy.

<figure><img src="../../.gitbook/assets/{39705184-0AB5-41DA-96F6-EA27AEC1E6DF}.png" alt=""><figcaption></figcaption></figure>
