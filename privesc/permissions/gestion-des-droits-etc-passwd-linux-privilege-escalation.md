---
icon: shield-halved
---

# Gestion des droits (/etc/passwd) - Élévation de privilèges Linux

Si nous filtrons les fichiers avec la **possibilité d'écriture** du système, dans ce cas le _/etc/passwd_

```bash
find / -writable 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231125003224.png" alt=""><figcaption></figcaption></figure>

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002628.png" alt=""><figcaption></figcaption></figure></div>

Avec **openssl**, si nous créons un mot de passe, il nous le renvoie au format SSL

```bash
openssl passwd
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002939.png" alt=""><figcaption></figcaption></figure></div>

Nous collons cette chaîne sur l'utilisateur root et il l'interprétera d'abord depuis le /etc/passwd que depuis le /etc/shadow :

<figure><img src="../../.gitbook/assets/Pasted image 20231125003422.png" alt=""><figcaption></figcaption></figure>
