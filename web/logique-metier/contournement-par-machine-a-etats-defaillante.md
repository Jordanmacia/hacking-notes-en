---
icon: lightbulb
---

# Contournement par machine à états défaillante

### Authentication bypass via flawed state machine

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-authentication-bypass-via-flawed-state-machine" %}

Ce laboratoire repose sur des hypothèses incorrectes concernant l’enchaînement des étapes du processus d’authentification. En exploitant cette machine à états mal conçue, il est possible de contourner l’authentification, d’accéder à l’interface d’administration et de supprimer l’utilisateur **carlos**.

Identifiants fournis :

* **Utilisateur :** wiener
* **Mot de passe :** peter

**Observation principale**

Le flux de connexion est découpé en plusieurs étapes successives, dont une étape intermédiaire de sélection de rôle.

L’application suppose que toutes les étapes sont exécutées dans l’ordre et que chaque requête a bien été validée avant de passer à la suivante.

**Étapes de l’exploitation**

1. Connexion avec les identifiants valides `wiener:peter`.
2. Après le login, l’application propose une étape de **sélection de rôle**.

<figure><img src="../../.gitbook/assets/{63EBA66C-DEAF-415F-9D3E-EC96C18DCCD6}.png" alt=""><figcaption></figcaption></figure>

* Cliquer sur _forward_ pour avancer dans le processus.
* Au moment de la requête GET vers le **role selector**, intercepter la requête.

<figure><img src="../../.gitbook/assets/{62FB8FD5-0978-4914-9A9F-C3F596FC720E}.png" alt=""><figcaption></figcaption></figure>

**Ne pas laisser la requête partir** : la bloquer ou la supprimer (_drop_).

* C’est à cette étape que la validation du rôle est effectuée.

<figure><img src="../../.gitbook/assets/{8DC352D5-6BD1-4A86-921D-ABCC671D43AE}.png" alt=""><figcaption></figcaption></figure>

Continuer le flux sans cette validation.

**Résultat**

L’application considère à tort que toutes les étapes ont été correctement validées.\
L’utilisateur accède directement au **panneau d’administration**, sans avoir sélectionné ni validé de rôle légitime.

À partir de là, il est possible de supprimer l’utilisateur **carlos** et de valider le laboratoire.

<figure><img src="../../.gitbook/assets/{4348027A-A520-4C3D-BBC6-0F1FA5ECC8F1}.png" alt=""><figcaption></figcaption></figure>
