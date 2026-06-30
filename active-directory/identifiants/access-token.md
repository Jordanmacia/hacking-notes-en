---
icon: key
---

# Jeton d'accès

#### Définition

Un **access token** est un objet Windows qui décrit le contexte de sécurité d’un processus ou d’un thread.

Lorsqu’un utilisateur se connecte, Windows vérifie ses identifiants.

Si l’authentification réussit, le système génère un token d’accès.

Chaque processus lancé au nom de cet utilisateur reçoit une copie de ce token.

#### Contenu d’un token

Un token peut contenir :

* le SID de l’utilisateur ;
* les SID des groupes ;
* les privilèges ;
* le niveau d’intégrité ;
* le type de token ;
* la logon session associée ;
* les informations liées à l’élévation UAC.

#### Utilité du token

Windows utilise le token pour déterminer si un processus ou un thread peut accéder à un objet sécurisé.

Exemples d’objets sécurisés :

* fichier ;
* dossier ;
* clé de registre ;
* service ;
* processus ;
* partage réseau ;
* objet Active Directory.

Lorsqu’un processus tente d’accéder à une ressource, Windows compare :

```bash
Token de l’utilisateur
        ↓
Permissions de l’objet
        ↓
Accès autorisé ou refusé
```

{% embed url="https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer" %}
