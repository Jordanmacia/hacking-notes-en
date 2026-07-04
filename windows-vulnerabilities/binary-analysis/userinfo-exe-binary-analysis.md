---
description: Analyze UserInfo.exe with dnSpy to understand behavior and extract sensitive information from a .NET binary.
icon: file-code
hidden: true
noIndex: true
noRobotsIndex: true
tags:
  - userinfo-exe
  - dnspy
  - dotnet-reversing
  - windows-binary-analysis
  - hardcoded-secrets
layout:
  tags:
    visible: false
---

# UserInfo.exe Binary Analysis

This note shows a simple Windows `.NET` binary analysis workflow: controlled execution, behavior observation, and dnSpy inspection to recover sensitive information.

## Preparation

Prepare the lab environment, transfer the archive, and configure name resolution if required.

<figure><img src="../../.gitbook/assets/image (1532).png" alt="UserInfo.exe lab preparation"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1533).png" alt="UserInfo.exe archive transferred"><figcaption></figcaption></figure>

## Controlled Execution

```powershell
./UserInfo.exe find -first * -last *
```

<figure><img src="../../.gitbook/assets/image (1534).png" alt="UserInfo.exe controlled execution"><figcaption></figcaption></figure>

## Analyze with dnSpy

{% embed url="https://github.com/dnSpy/dnSpy" %}

<figure><img src="../../.gitbook/assets/image (1535).png" alt="UserInfo.exe opened in dnSpy"><figcaption></figcaption></figure>

Search for strings, authentication functions, endpoints, and hardcoded secrets.

<figure><img src="../../.gitbook/assets/image (1537).png" alt="Searching UserInfo.exe code in dnSpy"><figcaption></figcaption></figure>

Set a breakpoint near the code path where the secret becomes readable.

<figure><img src="../../.gitbook/assets/image (1538).png" alt="Breakpoint set in dnSpy"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1539).png" alt="Recovered runtime secret in dnSpy"><figcaption></figcaption></figure>

## Key Points

* `.NET` binaries are often easy to decompile.
* Hardcoded secrets should be treated as compromised.
* Static analysis should be paired with controlled execution in a lab.
