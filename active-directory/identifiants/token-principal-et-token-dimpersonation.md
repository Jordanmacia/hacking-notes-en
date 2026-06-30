---
icon: key
---

# Jeton principal et jeton d'usurpation

#### Token principal

Chaque processus possède un **token principal**.

Ce token décrit le contexte de sécurité du compte utilisateur associé au processus.

Par défaut, Windows utilise ce token lorsqu’un processus interagit avec un objet sécurisé.

#### Token d’impersonation

Un thread peut aussi utiliser un **token d’impersonation**.

L’impersonation permet à un thread d’agir temporairement avec le contexte de sécurité d’un autre utilisateur ou client.

Un thread qui impersonne un client peut donc posséder :

* un token principal ;
* un token d’impersonation.
