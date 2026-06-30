---
icon: key
---

# Bypass simple d’une authentification à deux facteurs (2FA)

### 2FA simple bypass

{% embed url="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass" %}

Ce laboratoire utilise une authentification à deux facteurs qui peut être contournée. Nous disposons déjà d’un nom d’utilisateur et d’un mot de passe valides, mais nous n’avons pas accès au code 2FA envoyé à la victime. L’objectif consiste à accéder à la page de compte de Carlos.

```bash
Your credentials: wiener:peter
Victim's credentials carlos:montoya
```

<figure><img src="../../.gitbook/assets/{0BE8A5AC-9311-40A2-A0D5-1AC4BF391230}.png" alt=""><figcaption></figcaption></figure>

Après connexion avec les identifiants de Carlos, le serveur envoie un code 2FA par e-mail. En entrant ce code à 4 chiffres, la requête est envoyée en **POST** vers l’endpoint **/login2**.

<figure><img src="../../.gitbook/assets/{6DA8DC74-3130-4AB7-98CE-BA6C0AA0A5C4}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{E0B7211B-BDC9-45EF-BFFC-D15F6E9BFF90}.png" alt="" width="499"><figcaption></figcaption></figure>

Cependant, il est possible de contourner complètement cette étape. Au lieu de soumettre le code 2FA, il suffit de demander directement l’accès à **/my-account**. Le serveur ne vérifie pas correctement l’état de validation 2FA et autorise l’accès malgré l’absence de code.

<figure><img src="../../.gitbook/assets/{BBE6644C-6869-4046-9B20-37F42B4188C1}.png" alt="" width="563"><figcaption></figcaption></figure>
