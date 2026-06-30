---
icon: user-lock
---

# Références directes non sécurisées aux objets

### Insecure direct object references

{% embed url="https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references" %}

**Objectif du lab :** Les journaux de chat des utilisateurs sont stockés directement sur le système de fichiers du serveur et récupérés via des URL statiques. L’objectif est de trouver le mot de passe de l’utilisateur **carlos** puis de se connecter à son compte.

<figure><img src="../../.gitbook/assets/image (279).png" alt="" width="563"><figcaption></figcaption></figure>

On observe une fonctionnalité de messagerie avec une option permettant de télécharger la transcription du chat via une requête **GET**.

<figure><img src="../../.gitbook/assets/image (280).png" alt=""><figcaption></figcaption></figure>

L’URL prend la forme suivante :

```
/download-transcript/1.txt
```

En modifiant simplement l’identifiant du fichier dans l’URL, il est possible d’accéder aux transcriptions d’autres utilisateurs sans aucune protection. Par exemple :

<figure><img src="../../.gitbook/assets/image (281).png" alt=""><figcaption></figcaption></figure>

Ce fichier expose le contenu d’une conversation contenant **le mot de passe de carlos**.
