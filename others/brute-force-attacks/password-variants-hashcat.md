---
icon: key
---

# Variantes de mot de passe - Hashcat

**Génération de variantes avec Hashcat**

Avec **hashcat**, nous allons créer des variantes du mot de passe :

```bash
hashcat --stdout -r /usr/share/hashcat/rules/best64.rule password
```

<figure><img src="../../.gitbook/assets/image (741).png" alt=""><figcaption></figcaption></figure>

Nous allons ensuite tenter de cracker le hash en utilisant **hashcat** et le nouveau dictionnaire :

```bash
hashcat -m 3200 -a 0 hash passwords
```

Le mot de passe trouvé est : **PleaseSubscribe!21**

<figure><img src="../../.gitbook/assets/image (742).png" alt=""><figcaption></figcaption></figure>
