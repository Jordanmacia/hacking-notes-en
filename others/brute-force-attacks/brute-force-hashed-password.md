---
icon: key
---

# Force brute (mot de passe haché)

## JOHN:

`david:$1$e7NfNpNi$A6nCwOTqrNR2oDuIKirRZ/`

**Décryptage du Mot de Passe** :

Utilise `john` pour déchiffrer le mot de passe :

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash
```

`david:Nowonly4me`

<figure><img src="../../.gitbook/assets/image (2414).png" alt=""><figcaption></figcaption></figure>

## gpp-decrypt:

Utiliser `gpp-decrypt` pour décrypter les mots de passe stockés.

```bash
gpp-decrypt 'edBSHOwhZLTjt/QS9FeIcJ83mjWA98gw9guKOhJOdcqh+ZGMeXOsQbCpZ3xUjTLfCuNH8pG5aSVYdYw/NglVmQ'
```

<figure><img src="../../.gitbook/assets/image (1651).png" alt=""><figcaption></figcaption></figure>

## Hashcat :

```bash
hashcat -a 0 -m 500 hash /usr/share/wordlists/rockyou.txt
```

<figure><img src="../../.gitbook/assets/image (665).png" alt=""><figcaption></figcaption></figure>
