---
title: "Basic OS Command Injection | PortSwigger"
description: >-
  Basic OS Command Injection notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: terminal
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
    visible: true
  actions:
    visible: true
---
# Basic OS Command Injection

### OS Command Injection

{% embed URL="https://portswigger.net/web-security/os-command-injection/lab-simple" %}

This lab presents a vulnerability to injection of system commands into a product's stock verification tool. /
The application executes a shell command that includes the product and store credentials provided by the user, then directly returns the raw output of this command in the response.

The goal of the lab is to execute the **whoami** command to identify the current user name.

We find that, under Linux, when you enter a command like:

```bash
pwd
```

it is possible to chain multiple commands using a semicolon:

```bash
pwd;whoami
```

<figure><img src="../../.gitbook/assets/image (308).png" alt="" width="563"><figcaption></figcaption></figure>

In this case, two parameters are transmitted.

<figure><img src="../../.gitbook/assets/image (309).png" alt="" width="563"><figcaption></figcaption></figure>

If one inserts a **;** into one or the other, one can execute an arbitrary command because the backend uses a function of the type **system**.

Example:

```bash
productId=1&storeId=1;ls -l
```

<figure><img src="../../.gitbook/assets/image (310).png" alt=""><figcaption></figcaption></figure>
