---
title: iOS App Security
description: >-
  iOS application security covering app bundles, entitlements, local data, and runtime checks.
icon: apple-whole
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

# iOS App Security

## iOS App Security — Cheat Sheet

{% hint style="info" %}
**What is iOS App Security?**

iOS app security examines how an application stores data, trusts network peers, handles links and uses platform entitlements. Static bundle review and runtime observation reveal different behavior, and some checks require an instrumented device.
{% endhint %}

Static bundle commands labeled macOS use Apple tooling. Frida examples require a reachable device and instrumentation support; `observe.js` is a script you supply. Database and plist paths refer to copied application data.

<details open>

<summary>Bundle & Signing</summary>

{% code title="Extract an IPA into a dedicated directory" overflow="wrap" %}
```bash
unzip demo.ipa -d ipa-review
```
{% endcode %}

{% code title="Inspect identifiers, transport policy and URL schemes on macOS" overflow="wrap" %}
```bash
plutil -p ipa-review/Payload/Demo.app/Info.plist
```
{% endcode %}

{% code title="Inspect app signing entitlements on macOS" overflow="wrap" %}
```bash
codesign -d --entitlements :- ipa-review/Payload/Demo.app
```
{% endcode %}

{% code title="Inspect executable architecture and linked libraries on macOS" overflow="wrap" %}
```bash
file ipa-review/Payload/Demo.app/Demo
otool -L ipa-review/Payload/Demo.app/Demo
```
{% endcode %}

</details>

<details open>

<summary>Application Data & Resources</summary>

{% code title="Inspect printable executable strings" overflow="wrap" %}
```bash
strings ipa-review/Payload/Demo.app/Demo | rg 'https?://|api|token|password'
```
{% endcode %}

{% code title="Find embedded configuration and databases" overflow="wrap" %}
```bash
find ipa-review/Payload/Demo.app -type f \( -name '*.plist' -o -name '*.json' -o -name '*.db' \)
```
{% endcode %}

{% code title="Inspect a copied database without writes" overflow="wrap" %}
```bash
sqlite3 -readonly app.db '.tables'
```
{% endcode %}

{% code title="Inspect a site's universal-link association file" overflow="wrap" %}
```bash
curl -i https://app.example/.well-known/apple-app-site-association
```
{% endcode %}

</details>

<details open>

<summary>Instrumented Device</summary>

{% code title="List applications on the connected Frida device" overflow="wrap" %}
```bash
frida-ps -Uai
```
{% endcode %}

{% code title="Attach to an existing process ID" overflow="wrap" %}
```bash
frida -U -p 1234
```
{% endcode %}

{% code title="Spawn an app with a prepared observation script" overflow="wrap" %}
```bash
frida -U -f com.example.demo -l observe.js
```
{% endcode %}

{% code title="Inspect copied application preferences on macOS" overflow="wrap" %}
```bash
plutil -p Library/Preferences/com.example.demo.plist
```
{% endcode %}

</details>
