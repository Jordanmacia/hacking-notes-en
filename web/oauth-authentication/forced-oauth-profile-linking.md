---
title: "Forced OAuth Profile Linking | PortSwigger"
description: >-
  Forced OAuth Profile Linking notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Forced OAuth Profile Linking

### JForced OAuth Profile Linking

{% embed URL="https://portswigger.net/web-security/OAuth/lab-OAuth-forced-OAuth-profile-linking" %}

**Description of lab**

This lab offers a functionality to link a social network profile to a user account to connect via OAuth instead of using traditional authentication. /
Due to an unsecured implementation of the client-side OAuth stream, an attacker can divert this mechanism to associate its own social profile with another user's account.

Objective:/
Conduct a CSRF attack to link your social network profile to the site administrator account, then access the admin panel and delete user **carlos**.

Contraintes :

* The administrator systematically opens any content sent from the operating server.
* The administrator always has an active session on the blog site.

**Comptes disponibles**

* Site account: `wiener / peter`
* Social network profile: `peter.wiener / hotdog`

<figure><img src="../../.gitbook/assets/{9B021944-FC9E-4C73-9DB7-08132E7AB7A7}.png" alt=""><figcaption></figcaption></figure>

**Analysis of the OAuth mechanism**

* The site allows a classic connection via login and password.

<figure><img src="../../.gitbook/assets/{BDD5638A-9B29-4D3C-9D5D-18C54D3C0CCD}.png" alt=""><figcaption></figcaption></figure>

A connection via OAuth (social network) is also available.

<figure><img src="../../.gitbook/assets/{89AC4528-028A-406A-BC4C-451101EF9EE2}.png" alt=""><figcaption></figcaption></figure>

* An existing user can link a social network profile to his or her account.

During the link, an OAuth query is sent to the authentication point:

{% code overflow="wrap" %}
```http
GET /auth?client_id=s4z8vs36ubaet908r8qfn&redirect_uri=https://0ac30047040d749984bf3b740088002a.web-security-academy.net/oauth-linking&response_type=code&scope=openid%20profile%20email HTTP/2
```
{% endcode %}

After authentication, the user is redirected to a URL containing an OAuth code:

```http
GET /oauth-linking?code=pYNeIWIFHaUh_fmTub7fAYLzcyNAEvDoKMh9iljTU1Q HTTP/2
```

This code:

* Is for single use
* To link the OAuth profile to the currently authenticated account

<figure><img src="../../.gitbook/assets/{A9D8B5BA-F9CD-40E4-BD38-AFF0BBAC7822}.png" alt=""><figcaption></figcaption></figure>

**Exploitation of vulnerability**

1. Start the link procedure between your account and your social network profile.
2. Intercept and copy the `/OAuth-linking?code=...` URL.

<figure><img src="../../.gitbook/assets/{ECCD32A8-D5CE-4500-839C-4FB22D160CDE}.png" alt=""><figcaption></figcaption></figure>

Drop the request so that the code is not consumed.

From the operating server, send this URL to the administrator via a CSRF attack, for example using an iframe

{% code overflow="wrap" %}
```javascript
<iframe src="https://0ac30047040d749984bf3b740088002a.web-security-academy.net/oauth-linking?code=pYNeIWIFHaUh_fmTub7fAYLzcyNAEvDoKMh9iljTU1Q"></iframe>
```
{% endcode %}

The administrator loads the page:

<figure><img src="../../.gitbook/assets/{330F7921-1FBF-42B5-B2E6-1092A03CEAF4}.png" alt=""><figcaption></figcaption></figure>

OAuth code is consumed

<figure><img src="../../.gitbook/assets/{90C1F5AB-FC90-4ABF-A46B-A30DD3BA4409}.png" alt=""><figcaption></figcaption></figure>

The attacker's OAuth profile is linked to the administrator account

<figure><img src="../../.gitbook/assets/{1FF37DFD-0799-4E65-B448-ABD61F14B3AF}.png" alt=""><figcaption></figcaption></figure>
