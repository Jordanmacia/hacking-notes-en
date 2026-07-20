---
description: >-
  Burp Suite web penetration testing notes for Proxy interception, Repeater validation, Intruder automation, Comparer analysis, HTTP request manipulation, payload testing, authentication testing, vulnerability confirmation, and evidence collection.
icon: bug
tags:
  - burp-suite
  - web-pentesting
  - proxy
  - intruder
  - repeater
  - comparer
  - http-proxy
  - request-manipulation
  - payload-testing
  - authentication-testing
  - web-vulnerability-validation
  - manual-testing
  - web-application-security
  - evidence-collection
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
---

# Burp Suite

{% hint style="info" %}
**Burp Suite** is a widely used cybersecurity tool for assessing vulnerabilities in web applications. It offers a set of features that enable security professionals to identify, exploit and mitigate potential weaknesses in websites and applications through penetration testing and security analysis.
{% endhint %}

## Burp Suite Workflow

1. Configure the browser proxy and capture the request that represents the target behavior.
2. Use Proxy history to understand parameters, cookies, headers, redirects, and authentication state.
3. Send interesting requests to Repeater for manual validation with minimal payload changes.
4. Use Intruder only after confirming the payload position and expected response signal.
5. Compare requests and responses when the vulnerability depends on subtle differences in status, length, headers, or body content.

## Repeater:

> Repeater is a tool that allows users to resend and repeat HTTP and HTTPS requests. This is useful for testing different inputs and checking the server response. It is also useful for identifying vulnerabilities, as it allows users to test different values ​​and detect unexpected responses.

<figure><img src="../../.gitbook/assets/Pasted image 20230822111026.png" alt=""><figcaption></figcaption></figure>

## Intruder :

> Intruder: It is a tool used to automate brute force attacks. Users can set different payloads for different parts of the request, such as the URL, request body, and headers. Then, Intruder automates the execution of requests using different payloads and users can examine the responses to identify vulnerabilities.

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20230822114046.png" alt=""><figcaption></figcaption></figure></div>

## Proxy :

> Proxy: This is the main tool of Burp Suite and acts as an intermediary between the web browser and the web server. This allows users to intercept and modify HTTP and HTTPS requests and responses sent between the browser and the server. The Proxy is also useful for identifying vulnerabilities because it allows users to examine traffic and analyze requests and responses.

<figure><img src="../../.gitbook/assets/Pasted image 20230822112847.png" alt=""><figcaption></figcaption></figure>

## Comparer :

> Compare: It is a tool used to compare two HTTP or HTTPS requests. This is useful for detecting differences between requests and responses and analyzing application security.

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20230822121312.png" alt=""><figcaption></figcaption></figure></div>

<br>
