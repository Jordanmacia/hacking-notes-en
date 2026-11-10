---
title: "Username Enumeration via Different Responses | PortSwigger"
description: >-
  Username Enumeration via Different Responses notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: key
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
# Username Enumeration via Different Responses

### Username Enumeration via Different Responses

{% embed URL="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-different-responses" %}

The site is vulnerable to:

* enumeration of user names via different response messages;
* the gross-force password.

The aim is:

1. Find a valid username from a wordlist.
2. Brute-force the associated password, from another wordlist.
3. Log in and access the user account page.

<figure><img src="../../.gitbook/assets/{61DF05E8-D935-493C-A8BA-42F89F5BF167}.png" alt=""><figcaption></figcaption></figure>

#### Setup

* The site offers a classic **login** form.
* There are lists of **usernames** and **passwords** provided by the lab.
* The connection request is intercepted to send to **Burp Intruder**.

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

#### 1. User List

1. Intercept a connection attempt and send it to **Intruder**.
2. Place a payload on the **username** parameter.

<figure><img src="../../.gitbook/assets/{0A70DC87-588C-4D73-BCAF-F6C8640691A7}.png" alt=""><figcaption></figcaption></figure>

* Load the **wordlist of users** provided by the lab.

<figure><img src="../../.gitbook/assets/{046A8173-59EB-484C-ABCC-B98AFAA50EC1}.png" alt=""><figcaption></figcaption></figure>

1. Launch the attack and observe the answers (statute, length, etc.).

Note that for the user name **`apollo`**, the answer has a different **length** from the others.

→ This indicates that **`apollo`** is a valid **username**.

<figure><img src="../../.gitbook/assets/{299782D1-1A98-4977-89AD-8C95D9068556}.png" alt=""><figcaption></figcaption></figure>

#### 2. Brute Password Strength

1. Resume the login request with **username fixed to `apollo`**.
2. Send the query again in **Intruder**.
3. Place the payload this time on the **password** parameter.
4. Load the **passwordlist** provided.
5. Launch the attack and analyze the answers.

<figure><img src="../../.gitbook/assets/{2AFE17EE-304B-469A-AD9D-EBBAD864C983}.png" alt=""><figcaption></figcaption></figure>

The **`mustang`** password produces a different **response** (e.g. length or content) indicating a successful **connection**.

<figure><img src="../../.gitbook/assets/{E01944EF-74C1-4ACD-B148-FF4EB5AD9631}.png" alt=""><figcaption></figcaption></figure>

#### 3. Final Login

Valid credentials are:

* **Username :** `apollo`
* **Password :** `mustang`
