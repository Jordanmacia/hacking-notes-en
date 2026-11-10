---
title: "Google Dorks Cheat Sheet: Search Queries for Security Recon"
description: >-
  Google dorking queries for exposed files, backups, login panels, credentials and indexed assets, with GitHub, Shodan and Censys search equivalents.
icon: binoculars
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

# Google Dorks

## Google Dorks — Cheat Sheet

{% hint style="info" %}
**What are Google Dorks?**

Google dorking combines search operators to locate indexed material. Search results are incomplete and can be stale; a snippet or indexed URL should be verified against its current source before drawing conclusions.
{% endhint %}

<details open>

<summary>Core Google Operators</summary>

{% code title="Combine with any other operator" overflow="wrap" %}
```text
site:example.com
```
{% endcode %}

{% code title="Subdomain discovery" overflow="wrap" %}
```text
site:*.example.com -site:www.example.com
```
{% endcode %}

{% code title="URL/path matching" overflow="wrap" %}
```text
inurl:admin site:example.com
```
{% endcode %}

{% code title="Directory listings" overflow="wrap" %}
```text
intitle:"index of" site:example.com
```
{% endcode %}

{% code title="filetype: and ext: are interchangeable" overflow="wrap" %}
```text
filetype:pdf site:example.com
```
{% endcode %}

{% code title="Body-text search" overflow="wrap" %}
```text
intext:"password" site:example.com
```
{% endcode %}

{% code title="Operator combination" overflow="wrap" %}
```text
("confidential" OR "internal use only") site:example.com
```
{% endcode %}

</details>

<details open>

<summary>Exposed Files, Configs &amp; Backups</summary>

{% code title="Directory listing + backups" overflow="wrap" %}
```text
intitle:"index of" ("backup" OR "bak" OR "old") site:example.com
```
{% endcode %}

{% code title="Exposed database files" overflow="wrap" %}
```text
site:example.com ext:sql | ext:dbf | ext:mdb
```
{% endcode %}

{% code title="Config exposure" overflow="wrap" %}
```text
site:example.com ext:env | ext:ini | ext:conf | ext:cfg | ext:yml
```
{% endcode %}

{% code title="Stray backup/temp artifacts" overflow="wrap" %}
```text
site:example.com ext:log | ext:bak | ext:old | ext:swp | ext:~
```
{% endcode %}

{% code title="Document/PII leakage" overflow="wrap" %}
```text
site:example.com ext:xls | ext:xlsx | ext:csv intext:email
```
{% endcode %}

{% code title="Exposed VCS metadata" overflow="wrap" %}
```text
intitle:"index of" ".git" site:example.com
```
{% endcode %}

</details>

<details open>

<summary>Login Panels &amp; Dashboards</summary>

{% code title="Auth surface mapping" overflow="wrap" %}
```text
site:example.com inurl:login | inurl:signin | inurl:admin | inurl:portal
```
{% endcode %}

{% code title="DB admin panels" overflow="wrap" %}
```text
intitle:"phpMyAdmin" "Welcome to phpMyAdmin" site:example.com
```
{% endcode %}

{% code title="Monitoring dashboards" overflow="wrap" %}
```text
intitle:"Grafana" inurl:/login site:example.com
```
{% endcode %}

{% code title="CI/CD interfaces" overflow="wrap" %}
```text
intitle:"Dashboard [Jenkins]" site:example.com
```
{% endcode %}

{% code title="CMS login discovery" overflow="wrap" %}
```text
inurl:"/wp-login.php" | inurl:"/wp-admin" site:example.com
```
{% endcode %}

</details>

<details open>

<summary>Exposed Credentials &amp; Keys</summary>

{% code title="Leaked .env secrets" overflow="wrap" %}
```text
site:example.com ext:env intext:DB_PASSWORD
```
{% endcode %}

{% code title="Private key exposure" overflow="wrap" %}
```text
intext:"-----BEGIN RSA PRIVATE KEY-----" site:example.com
```
{% endcode %}

{% code title="Cloud credential leakage" overflow="wrap" %}
```text
site:example.com intext:"AKIA" ext:txt | ext:log | ext:env
```
{% endcode %}

{% code title="Token/secret in JSON" overflow="wrap" %}
```text
filetype:json intext:"api_key" | intext:"client_secret" site:example.com
```
{% endcode %}

</details>

<details open>

<summary>GitHub Code Search Equivalents</summary>

{% code title="GitHub code search" overflow="wrap" %}
```text
org:exampleorg AWS_SECRET_ACCESS_KEY
```
{% endcode %}

{% code title="GitHub filename filter" overflow="wrap" %}
```text
filename:.env DB_PASSWORD
```
{% endcode %}

{% code title="GitHub new search syntax" overflow="wrap" %}
```text
org:exampleorg path:**/config language:yaml "password:"
```
{% endcode %}

{% code title="Committed private keys" overflow="wrap" %}
```text
org:exampleorg "-----BEGIN PRIVATE KEY-----"
```
{% endcode %}

</details>

<details open>

<summary>Shodan &amp; Censys Equivalents</summary>

{% code title="Shodan host/title filter" overflow="wrap" %}
```text
hostname:example.com http.title:"Login"
```
{% endcode %}

{% code title="Shodan cert pivot" overflow="wrap" %}
```text
ssl.cert.subject.cn:example.com port:443 http.status:200
```
{% endcode %}

{% code title="Shodan service fingerprinting" overflow="wrap" %}
```text
product:"Apache httpd" country:US http.title:"Index of"
```
{% endcode %}

{% code title="Censys host query" overflow="wrap" %}
```text
services.tls.certificates.leaf_data.subject.common_name=example.com and services.service_name=HTTP
```
{% endcode %}

</details>
