---
icon: user-lock
---

# Authentification et autorisation dans Windows

<details>

<summary>Ressources</summary>

{% embed url="https://learn.microsoft.com/en-us/windows/win32/secauthz/access-tokens" %}

{% embed url="https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/credentials-processes-in-windows-authentication#BKMK_CrentialInputForUserLogon" %}

</details>

> **Contexte** : cette section explique comment Windows gère l’authentification, les sessions de connexion, les tokens d’accès et les informations d’identification en mémoire ou en cache. Les manipulations décrites sont réalisées dans un **laboratoire autorisé** afin de comprendre les risques liés à la compromission d’un poste Windows dans un domaine Active Directory.

#### Principe général

Lorsqu’un utilisateur s’authentifie correctement sur Windows, le système crée une **logon session**, c’est-à-dire une session de connexion.

Le paquet d’authentification transmet ensuite des informations à la **LSA**, ou **Local Security Authority**.

La LSA utilise ces informations pour créer un **access token** associé au nouvel utilisateur.

Ce token contient notamment :

* l’identité de l’utilisateur ;
* les groupes auxquels il appartient ;
* ses privilèges ;
* son niveau d’intégrité ;
* un identifiant unique local appelé **LUID** ;
* le contexte de sécurité de la session.

Le **LUID**, ou **Locally Unique Identifier**, permet d’identifier localement une session de connexion.
