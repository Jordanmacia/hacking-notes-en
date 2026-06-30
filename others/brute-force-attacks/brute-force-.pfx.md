---
icon: folder-tree
---

# Force brute (.pfx)

<figure><img src="../../.gitbook/assets/image (1627).png" alt=""><figcaption></figcaption></figure>

```bash
openssl pkcs12 -in legacyy_dev_auth.pfx -nocerts -out priv-key.pem -nodes
```

<figure><img src="../../.gitbook/assets/image (1628).png" alt=""><figcaption></figcaption></figure>

#### Pour cracker à un fichier pfx en craquant le mot de passe, on utilisera l'outil crackpkcs12.

{% embed url="https://github.com/crackpkcs12/crackpkcs12" %}

```bash
crackpkcs12 -d /usr/share/wordlists/rockyou.txt legacyy_dev_auth.pfx
```

<figure><img src="../../.gitbook/assets/image (1630).png" alt=""><figcaption></figcaption></figure>

### **Obtention de la clé privée et du certificat à partir du fichier .PFX**

Récupération de la clé privée

<figure><img src="../../.gitbook/assets/image (1632).png" alt=""><figcaption></figcaption></figure>

Récupération du certificat

```bash
openssl pkcs12 -in legacyy_dev_auth.pfx -nokeys -out certificate.pem
```

<figure><img src="../../.gitbook/assets/image (1633).png" alt=""><figcaption></figcaption></figure>
