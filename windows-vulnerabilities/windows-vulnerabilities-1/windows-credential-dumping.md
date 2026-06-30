---
description: >-
  Rechercher des identifiants Windows dans les fichiers de déploiement et de
  configuration.
icon: file-lines
---

# Identifiants dans les fichiers Windows

{% hint style="info" %}
Windows peut conserver des identifiants dans des fichiers de déploiement, de réponse ou de configuration. Ces fichiers sont particulièrement intéressants après un accès local limité.
{% endhint %}

## Fichiers à vérifier

```
C:\Windows\Panther\unattend.xml
C:\Windows\Panther\Autounattend.xml
```

Si un mot de passe est stocké en clair, il peut être réutilisable. Si l'attribut `plaintext` vaut `false`, le secret est chiffré et doit être traité différemment.

<figure><img src="../../.gitbook/assets/image (2922).png" alt=""><figcaption></figcaption></figure>

## À retenir

* Chercher d'abord les fichiers de déploiement Windows.
* Vérifier les attributs indiquant si le mot de passe est clair ou chiffré.
* En durcissement, supprimer les fichiers de réponse après installation et éviter les secrets persistants.
