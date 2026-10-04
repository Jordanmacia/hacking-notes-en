---
title: Mobile Security
description: >-
  Mobile security fundamentals spanning application data, interfaces, permissions, and devices.
icon: mobile-screen-button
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

# Mobile Security

## Mobile Security — Cheat Sheet

{% hint style="info" %}
**What is Mobile Security?**

Mobile security covers protection and assessment of mobile devices, applications, data, and communication channels.
{% endhint %}

Replace `com.example.demo` and executable names with the application under review. `run-as` normally requires a debuggable Android package; Frida requires device instrumentation support and your own `observe.js` script.

<details open>

<summary>Device Inventory</summary>

{% code title="Identify connected Android devices" overflow="wrap" %}
```bash
adb devices -l
```
{% endcode %}

{% code title="Inspect Android OS and security patch versions" overflow="wrap" %}
```bash
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.security_patch
```
{% endcode %}

{% code title="Enumerate third-party Android packages" overflow="wrap" %}
```bash
adb shell pm list packages -3
```
{% endcode %}

{% code title="Enumerate Frida-visible applications" overflow="wrap" %}
```bash
frida-ps -Uai
```
{% endcode %}

</details>

<details open>

<summary>Static Review</summary>

{% code title="Locate APK paths for an installed package" overflow="wrap" %}
```bash
adb shell pm path com.example.demo
```
{% endcode %}

{% code title="Inspect APK manifest configuration" overflow="wrap" %}
```bash
apkanalyzer manifest print demo.apk
```
{% endcode %}

{% code title="Decode APK resources into a review directory" overflow="wrap" %}
```bash
apktool d demo.apk -o demo-decoded
```
{% endcode %}

{% code title="Inspect an extracted iOS bundle plist on macOS" overflow="wrap" %}
```bash
plutil -p Payload/Demo.app/Info.plist
```
{% endcode %}

</details>

<details open>

<summary>Runtime Observation</summary>

{% code title="Filter Android logs to a single process" overflow="wrap" %}
```bash
adb logcat --pid=$(adb shell pidof -s com.example.demo)
```
{% endcode %}

{% code title="Inspect debug-build private storage through run-as" overflow="wrap" %}
```bash
adb shell run-as com.example.demo ls -la
```
{% endcode %}

{% code title="Forward an application service port through ADB" overflow="wrap" %}
```bash
adb forward tcp:9000 tcp:9000
```
{% endcode %}

{% code title="Attach a prepared observation script" overflow="wrap" %}
```bash
frida -U -n Demo -l observe.js
```
{% endcode %}

</details>
