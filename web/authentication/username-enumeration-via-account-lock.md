---
title: "Username Enumeration via Account Lockout | PortSwigger"
description: >-
  Username Enumeration via Account Lockout notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Username Enumeration via Account Lockout

### Username Enumeration via Account Lock

{% embed URL="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-account-lock" %}

The application sets up an account lock after several failed attempts, but the logic is imperfect. It can be used to:

1. Find a valid user name.
2. Force your password brutally.
3. Go to his account page.

The lists provided are:

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

* The **locking of the account** occurs ** only if the username is valid**.
* For non-existent users, even after several attempts, the behavior remains different (no real lock, same message/response).
* One can therefore distinguish an existing user from a non-existing user only by observing the answers.

<figure><img src="../../.gitbook/assets/{990C1E33-5174-47C2-A076-89DB667CAD9C}.png" alt=""><figcaption></figcaption></figure>

#### 1. Detection of a Valid Username

1. Send login requests in **Intruder Mode** with the **Cluster Bomb** technique:
* A set of candidates for the  username  field.
* A set of passwords to cause several failures.
2. Configure a ** correspondence rule (regex)** to filter the answers that contain the message:
* `Invalid username or password.`

<figure><img src="../../.gitbook/assets/{51BE5C26-72E2-49CE-B656-0A5E055B0999}.png" alt=""><figcaption></figcaption></figure>

* Analyse results:
* **Invalid** accounts maintain consistent behaviour.
* For a valid ** account**, after a number of failed tests, the response changes (locking).

<figure><img src="../../.gitbook/assets/{5623C231-62EC-451F-A3C0-D01CED6E3857}.png" alt=""><figcaption></figcaption></figure>

1. Looking at the answers, we notice that the user name **`akamai`** differs from the others and reveals this behavior related to account locking. /
→ **`akamai` is identified as a valid user name. **

#### 2. Gross Strength of Valid Account Password

1. Once `akamai` has been identified as a valid user, Intruder is restarted in **mode Sniper**:
* The  username  field remains attached to `akamai`.
* Only the **password** is used with the wordlist provided ( Authentication lab passwords ).

<figure><img src="../../.gitbook/assets/{61A289C6-CD3D-4AA5-9EDF-5811F764EF0E}.png" alt=""><figcaption></figcaption></figure>

1. The responses are reviewed again, including:
* The ** HTTP status code**.
* The body size of the answer.
* Absence or modification of error message.
2. When testing the **`chelsea`** password, the answer is different (e.g. ** HTTP code different** from other attempts). /
→ It is deduced that the torque **`akamai` / `chelsea`** is correct.

<figure><img src="../../.gitbook/assets/{49B33C8D-8AAB-4470-8A77-2C2A510ED0E5}.png" alt=""><figcaption></figcaption></figure>
