---
icon: key
---

# Authentification interactive

#### Définition

L’authentification est dite **interactive** lorsque l’utilisateur fournit directement ses informations de connexion.

Exemples :

* connexion via l’écran de login Windows ;
* ouverture d’une session locale ;
* saisie directe d’un nom d’utilisateur et d’un mot de passe.

Dans ce cas, la **LSA** réalise l’authentification interactive.

Si l’authentification réussit :

1. une logon session est créée ;
2. des informations d’identification sont stockées pour la session ;
3. un token d’accès est généré ;
4. les processus lancés par l’utilisateur héritent de ce contexte de sécurité.

<figure><img src="../../.gitbook/assets/image (3287).png" alt="" width="384"><figcaption></figcaption></figure>
