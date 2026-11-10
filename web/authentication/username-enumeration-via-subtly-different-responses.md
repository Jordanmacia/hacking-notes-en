---
title: "Username Enumeration via Subtly Different Responses | PortSwigger"
description: >-
  Username Enumeration via Subtly Different Responses notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Username Enumeration via Subtly Different Responses

### Username Enumeration via Subtly Different Respons

{% embed URL="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-subtly-different-responses" %}

The site is slightly vulnerable to the enumeration of user names as well as to the gross password force. /
An account uses a username and password present in the provided wordlists. /
Purpose: Find a valid user name, brute-force password, and then access the **My account** page.

#### Lab Data

* Wordlist of user names ( Authentication lab users ).
* Password Wordlist ( Authentication lab passwords ).
* Standard login form.

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

#### Step 1 – User Name List

1. Intercept the login form request and send it to **Intruder**.

<figure><img src="../../.gitbook/assets/{A9AEDE98-3182-4F84-8B46-6CDE553E6F73}.png" alt=""><figcaption></figcaption></figure>

* Run an attack on the **username** parameter using the user name wordlist.
* By default, the server returns the message:/
`Invalid username or password`.

<figure><img src="../../.gitbook/assets/{67CBD3B5-A971-4FB9-BC5F-AE3223CE9A7A}.png" alt=""><figcaption></figcaption></figure>

* In **settings**dIntruder, set a condition for **do not match** this generic answer (in order to filter identical responses).

<figure><img src="../../.gitbook/assets/{5511E563-9259-4565-8B7A-F2D5BB4378E2}.png" alt=""><figcaption></figcaption></figure>

* In observing the results, we find an entry whose response differs slightly: /
a response without the usual point in the message, associated with the user **alpha**.

<figure><img src="../../.gitbook/assets/{A935B1D0-1C22-4C85-9E6E-5086C6E04B2B}.png" alt=""><figcaption></figcaption></figure>

It is deduced that **alpha** is a valid user name.

<figure><img src="../../.gitbook/assets/{3C49C1D2-8AA1-4E3F-A462-37A47F7A4F6E}.png" alt=""><figcaption></figcaption></figure>

#### Step 2 – Brute Password Strength

1. Keep the same login request, with **alpha** fixed as username.
2. Configure Intruder to attack the **password** parameter, using the password wordlist.
3. Launch the attack and compare server responses.
4. For the password **123456**, the answer is a **302** marked as  ok  in the notes, indicating that the connection attempt was successful.

<figure><img src="../../.gitbook/assets/{BA33590D-70A6-451D-8F07-77A448F154FA}.png" alt=""><figcaption></figcaption></figure>
