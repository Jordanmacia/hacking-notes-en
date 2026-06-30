---
icon: diagram-project
---

# Collecte avec SharpHound

### Objectif

**SharpHound** est le collecteur utilisé par BloodHound.

Il récupère les informations Active Directory nécessaires pour créer les graphes.

{% embed url="https://github.com/SpecterOps/BloodHound-Legacy/blob/master/Collectors/SharpHound.exe" %}

### Exécution sur une machine Windows

Sur `WS01`, placer `SharpHound.exe`, puis exécuter :

{% code overflow="wrap" %}
```powershell
.\SharpHound.exe -c All
```
{% endcode %}

L’option `-c All` collecte toutes les catégories disponibles.

Exemples de données collectées :

utilisateurs ;\
groupes ;\
ordinateurs ;\
sessions ;\
ACL ;\
administrateurs locaux ;\
GPO ;\
relations de domaine.

<figure><img src="../../.gitbook/assets/image (3231).png" alt=""><figcaption></figcaption></figure>

### Résultat de SharpHound

SharpHound génère généralement :

* un fichier `.zip` contenant les données ;
* parfois un fichier de log.

On transfère ensuite le fichier `.zip` vers la machine Linux, puis on l’importe dans BloodHound par glisser-déposer.

<figure><img src="../../.gitbook/assets/image (3232).png" alt=""><figcaption></figcaption></figure>
