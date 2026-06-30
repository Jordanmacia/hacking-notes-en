---
icon: key
---

# Extraction de la base SAM

### Qu’est-ce que la SAM ?

La **SAM**, ou **Security Account Manager**, est une base locale Windows contenant les comptes locaux de la machine.

Elle contient notamment des informations liées :

* aux utilisateurs locaux ;
* aux groupes locaux ;
* aux hashes des comptes locaux.

### Accès nécessaire

Pour accéder à la SAM, il faut des privilèges élevés.

Dans le lab, on utilise :

```bash
privilege::debug

token::elevate
```

L’objectif est de passer dans un contexte plus privilégié afin d’accéder aux secrets locaux.

<figure><img src="../../.gitbook/assets/{4114D558-5DFC-47E4-B42F-C62F694DB477}.png" alt=""><figcaption></figcaption></figure>

### Dump de la SAM

Dans le lab :

```bash
lsadump::sam
```

Cette commande permet d’extraire les informations de la base SAM locale.

<figure><img src="../../.gitbook/assets/{9D4AA135-7EFE-4A48-9F49-26BD3789698E}.png" alt=""><figcaption></figcaption></figure>
