---
icon: terminal
---

# Convertir une clé PuTTY en OpenSSH

### Convertir la clé PuTTY au format OpenSSH

Nous devons convertir la clé PuTTY en format OpenSSH:

```bash
puttygen key.ppk -O private-openssh -o id_rsa
```

Ensuite, assurez-vous que votre clé privée a les bonnes permissions :

```bash
chmod 600 id_rsa
```

#### **Se connecter au serveur SSH**

```bash
ssh -i id_rsa root@10.10.11.227
```

<figure><img src="../.gitbook/assets/image (730).png" alt=""><figcaption></figcaption></figure>
