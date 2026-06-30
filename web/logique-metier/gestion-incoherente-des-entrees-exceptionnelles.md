---
icon: lightbulb
---

# Gestion incohérente des entrées exceptionnelles

### Inconsistent handling of exceptional input

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-inconsistent-handling-of-exceptional-input" %}

**Description du laboratoire**

Ce laboratoire présente une mauvaise validation des entrées utilisateur dans le processus d’inscription. Cette faille logique permet d’obtenir un accès à des fonctionnalités administratives normalement réservées aux employés.\
Objectif : accéder au panneau d’administration et supprimer l’utilisateur **carlos**.

<figure><img src="../../.gitbook/assets/{F003D286-BE02-4F2A-A816-581F8D5EEF6F}.png" alt=""><figcaption></figcaption></figure>

**Observation initiale**

Lors de l’inscription, un email de validation est envoyé à l’adresse fournie.\
Le serveur d’exploitation reçoit **tous les emails** associés au domaine et à ses sous-domaines :

```bash
@exploit-0a8c00a504628ac58246f51601c6009c.exploit-server.net
```

<figure><img src="../../.gitbook/assets/{063204D9-9DAA-44FD-87D3-B28E73186EE9}.png" alt=""><figcaption></figcaption></figure>

Ainsi, toute adresse créée avec ce domaine ou ses sous-domaines est recevable.

<figure><img src="../../.gitbook/assets/{73C4204C-B05E-4969-9F0E-374462F4F4DE}.png" alt=""><figcaption></figcaption></figure>

**Comportement anormal identifié**

En créant une adresse email contenant un très grand nombre de caractères avant le symbole `@`, on constate que le champ **“Your email is”** est tronqué côté serveur à **255 caractères**.

{% code overflow="wrap" %}
```bash
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA@exploit-0a8c00a504628ac58246f51601c6009c.exploit-server.net
```
{% endcode %}

Cette limite provoque une incohérence entre la valeur réellement stockée et celle affichée ou utilisée pour les contrôles de sécurité.

<figure><img src="../../.gitbook/assets/{DE810C79-066D-481B-A041-FDD7561AE051}.png" alt=""><figcaption></figcaption></figure>

**Exploitation de la faille**

L’objectif est de forcer le tronquage afin que l’email enregistré se termine exactement par le domaine de confiance `dontwannacry.com`.

Vérification de la longueur :

{% code overflow="wrap" %}
```bash
eecho -n "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA@dontwannacry.com" | wc -c
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{74ECAC2C-F3D0-4129-A380-21927E7EFF8B}.png" alt=""><figcaption></figcaption></figure>

Une fois les 255 caractères atteints, on construit l’adresse finale de cette manière :

{% code overflow="wrap" %}
```bash
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA@dontwannacry.com.exploit-0a8c00a504628ac58246f51601c6009c.exploit-server.net
```
{% endcode %}

Le serveur d’exploitation reçoit bien l’email, car il accepte tous les sous-domaines.

<figure><img src="../../.gitbook/assets/{5754FFC3-BB9A-493B-93FC-4DCE114D9A0F}.png" alt=""><figcaption></figcaption></figure>

L’application, après troncature, interprète l’adresse comme appartenant au domaine `dontwannacry.com`.

<figure><img src="../../.gitbook/assets/{93850A5C-CF01-4546-B764-B99452FC0F3B}.png" alt=""><figcaption></figcaption></figure>

Le compte est considéré comme interne ou de confiance.\
Une fois connecté, l’accès au **panneau d’administration** est autorisé sans contrôle supplémentaire.

<figure><img src="../../.gitbook/assets/{C6B8D516-BD7F-4F2B-9990-8657AE424C98}.png" alt=""><figcaption></figcaption></figure>
