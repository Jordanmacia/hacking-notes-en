---
icon: lightbulb
---

# Règles métier mal appliquées

### Flawed enforcement of business rules

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-flawed-enforcement-of-business-rules" %}

Ce laboratoire contient une faille logique dans le processus d’achat.\
L’objectif est d’exploiter cette faiblesse afin d’acheter une **“Lightweight l33t leather jacket”** à un prix non prévu.

Identifiants fournis :

* **Utilisateur** : `wiener`
* **Mot de passe** : `peters`

**Analyse du système de coupons**

Après connexion, le site fournit automatiquement un coupon de bienvenue :

<figure><img src="../../.gitbook/assets/image (230).png" alt=""><figcaption></figcaption></figure>

**NEWCUST5** → réduction de 5 €

<figure><img src="../../.gitbook/assets/image (231).png" alt=""><figcaption></figcaption></figure>

Ensuite, en s’inscrivant à la newsletter, un second coupon est attribué :

<figure><img src="../../.gitbook/assets/image (232).png" alt=""><figcaption></figcaption></figure>

* **SIGNUP30** → réduction de 30 €

<figure><img src="../../.gitbook/assets/image (233).png" alt=""><figcaption></figcaption></figure>

Chaque coupon est valide individuellement et fonctionne correctement lorsqu’il est utilisé seul.

<figure><img src="../../.gitbook/assets/image (234).png" alt="" width="563"><figcaption></figcaption></figure>

**Problème de logique métier**

Le système applique une vérification insuffisante sur l’utilisation des coupons :

* La validation ne contrôle **que le dernier coupon appliqué**
* Il n’existe **aucune vérification globale** empêchant la réutilisation ou l’enchaînement des mêmes coupons

**Exploitation de la faille**

En alternant les deux coupons, il est possible de contourner la logique prévue :

```bash
NEWCUST5
SIGNUP30
NEWCUST5
SIGNUP30
NEWCUST5
SIGNUP30
```

Chaque nouveau coupon est accepté car la vérification ne compare que le coupon précédent.

**Résultat**

En répétant cette séquence, le prix total de la veste est progressivement réduit jusqu’à atteindre :

* **Total : 0 €**

<figure><img src="../../.gitbook/assets/image (236).png" alt="" width="563"><figcaption></figcaption></figure>
