---
title: "Mobile Security Cheat Sheet: Android, iOS, Frida and Objection"
description: >-
  Android and iOS testing commands for static analysis, ADB, traffic interception, runtime inspection and instrumentation with Frida and Objection.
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

<summary>Android Static Analysis</summary>

{% code title="Decompile APK resources and manifest" overflow="wrap" %}
```text
apktool d app.apk -o output/
```
{% endcode %}

{% code title="Decompile APK to Java source code" overflow="wrap" %}
```text
jadx -d output/ app.apk
```
{% endcode %}

{% code title="Find hardcoded secrets in decompiled APK" overflow="wrap" %}
```bash
grep -r "password\|apikey\|secret\|token" output/ --include="*.xml" --include="*.java"
```
{% endcode %}

{% code title="Find exported components in AndroidManifest" overflow="wrap" %}
```bash
cat output/AndroidManifest.xml | grep -E "android:exported|android:permission"
```
{% endcode %}

{% code title="API keys often stored in strings.xml" overflow="wrap" %}
```bash
cat output/res/values/strings.xml
```
{% endcode %}

</details>

<details open>

<summary>Android Dynamic Analysis (ADB)</summary>

{% code title="List running activities and intents" overflow="wrap" %}
```bash
adb shell dumpsys activity | grep -i "intent\|component"
```
{% endcode %}

{% code title="Filter logcat for sensitive data leaks" overflow="wrap" %}
```bash
adb logcat | grep -i "password\|token\|secret\|error"
```
{% endcode %}

{% code title="App private files (debuggable apps only)" overflow="wrap" %}
```bash
adb shell run-as com.target.app ls /data/data/com.target.app/
```
{% endcode %}

{% code title="Content provider access — may expose data without auth" overflow="wrap" %}
```bash
adb shell content query --uri content://com.target.app.provider/
```
{% endcode %}

{% code title="Launch exported activity directly via ADB" overflow="wrap" %}
```bash
adb shell am start -n com.target.app/.SomeInternalActivity
```
{% endcode %}

</details>

<details open>

<summary>Android Traffic Interception</summary>

{% code title="Route device traffic through Burp on PC" overflow="wrap" %}
```bash
adb reverse tcp:8080 tcp:8080
```
{% endcode %}

{% code title="Bypass SSL pinning via Frida script" overflow="wrap" %}
```bash
frida -U -l ssl-pinning-bypass.js -f com.target.app
```
{% endcode %}

{% code title="Trust user certificates via network security config" overflow="wrap" %}
```text
Edit network_security_config.xml to add <certificates src="user"/> under <trust-anchors>
```
{% endcode %}

</details>

<details open>

<summary>iOS Static Analysis</summary>

{% code title="Extract Objective-C class headers from binary" overflow="wrap" %}
```text
class-dump -H target.app/Target -o headers/
```
{% endcode %}

{% code title="Find secrets in iOS binary strings" overflow="wrap" %}
```bash
strings target.app/Target | grep -iE "api|key|secret|token|password"
```
{% endcode %}

{% code title="Find sensitive data in plist files" overflow="wrap" %}
```bash
find . -name "*.plist" | xargs grep -l "password\|key\|token"
```
{% endcode %}

</details>

<details open>

<summary>iOS Dynamic Analysis (Frida/Objection)</summary>

{% code title="Start interactive Objection exploration session" overflow="wrap" %}
```bash
objection -g com.target.app explore
```
{% endcode %}

{% code title="Disable SSL pinning via Objection" overflow="wrap" %}
```bash
ios sslpinning disable
```
{% endcode %}

{% code title="Dump iOS Keychain entries via Objection" overflow="wrap" %}
```bash
ios keychain dump
```
{% endcode %}

{% code title="Dump NSUserDefaults key-value store" overflow="wrap" %}
```bash
ios nsuserdefaults get
```
{% endcode %}

{% code title="List all Objective-C classes loaded at runtime" overflow="wrap" %}
```bash
ios hooking list classes
```
{% endcode %}

{% code title="Monitor all method calls on a class" overflow="wrap" %}
```bash
ios hooking watch class ClassName
```
{% endcode %}

</details>

<details open>

<summary>Frida Scripts</summary>

{% code title="Bypass jailbreak/root detection via Frida" overflow="wrap" %}
```bash
frida -U -l bypass-jailbreak.js com.target.app
```
{% endcode %}

{% code title="Frida: override TrustManager to disable certificate validation (Android)" overflow="wrap" %}
```javascript
Java.perform(function() {
  var TrustManager = Java.use('javax.net.ssl.X509TrustManager');
  // Override checkServerTrusted to bypass SSL pinning
});
```
{% endcode %}

</details>
