---
icon: key
---

# Authentification défaillante

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Introduction à l'authentification</h4></td><td></td><td><a href="introduction-to-authentication.md">introduction-to-authentication.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Attaques par force brute</h4></td><td></td><td><a href="brute-force-attacks.md">brute-force-attacks.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Attaques par mot de passe</h4></td><td></td><td><a href="password-attacks.md">password-attacks.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Contournements d'authentification</h4></td><td></td><td><a href="authentication-bypasses.md">authentication-bypasses.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Attaques de session</h4></td><td></td><td><a href="session-attacks.md">session-attacks.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Évaluation des compétences</h4></td><td></td><td><a href="skill-assessment.md">skill-assessment.md</a></td></tr></tbody></table>

<figure><img src="../../../../../.gitbook/assets/image (36).png" alt="" width="563"><figcaption></figcaption></figure>

<table data-card-size="large" data-view="cards"><thead><tr><th data-type="content-ref"></th><th data-hidden></th><th data-hidden data-type="checkbox"></th></tr></thead><tbody><tr><td><a href="introduction-to-authentication.md">introduction-to-authentication.md</a></td><td></td><td>false</td></tr><tr><td><a href="../login-brute-forcing/brute-force-attacks.md">brute-force-attacks.md</a></td><td></td><td>false</td></tr><tr><td><a href="password-attacks.md">password-attacks.md</a></td><td></td><td>false</td></tr><tr><td><a href="authentication-bypasses.md">authentication-bypasses.md</a></td><td></td><td>false</td></tr><tr><td><a href="session-attacks.md">session-attacks.md</a></td><td></td><td>false</td></tr><tr><td><a href="../../../../../others/brute-force-attacks/brute-force-.zip.md">brute-force-.zip.md</a></td><td></td><td>false</td></tr></tbody></table>

<details>

<summary>Cheatsheet</summary>

### Categories of Authentication

* Knowledge: passwords, PINs, ...
* Ownership: ID cards, TOTP
* Inherence: Biometric authentication

### Brute-Force Attacks

* User Enumeration
* Brute-Forcing Passwords
* Brute-Forcing Password Reset Tokens
* Brute-Forcing 2FA Codes
* Bypassing Brute-Force Protection
  * Rate Limit: `X-Forwarded-For` HTTP Header
  * CAPTCHAs: Look for CAPTCHA solution in HTML code

### Password Attacks

* Default Credentials
  * [CIRT.net](https://www.cirt.net/passwords)
  * [SecLists Default Credentials](https://github.com/danielmiessler/SecLists/tree/master/Passwords/Default-Credentials)
  * [SCADA](https://github.com/scadastrangelove/SCADAPASS/tree/master)
* Vulnerable Password Reset
  * Guessable Security Questions
  * Username Injection in Reset Request

### Authentication Bypasses

* Accessing the protected page directly
* Manipulating HTTP Parameters to access protected pages

### Session Attacks

* Brute-Forcing cookies with insufficient entropy
* Session Fixation
  * Attacker obtains valid session identifier
  * Attacker coerces victim to use this session identifier (social engineering)
  * Victim authenticates to the vulnerable web application
  * Attacker knows the victim's session identifier and can hijack their account
* Improper Session Timeout
  * Sessions should expire after an appropriate time interval
  * Session validity duration depends on the web application

</details>

<details>

<summary>Resources</summary>

* [CyberChef](https://github.com/s0md3v/Decodify)
* [Decodify](https://gchq.github.io/CyberChef/)

</details>
