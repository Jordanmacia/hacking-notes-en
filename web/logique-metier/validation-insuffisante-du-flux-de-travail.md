---
icon: lightbulb
---

# Validation insuffisante du flux de travail

### Insufficient workflow validation

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-insufficient-workflow-validation" %}

**Description du laboratoire**

Ce laboratoire repose sur des hypothèses incorrectes concernant l’enchaînement logique des étapes du processus d’achat. L’application ne vérifie pas correctement que toutes les conditions nécessaires (notamment le paiement effectif) ont bien été respectées avant de valider une commande.

**Objectif :**\
Exploiter cette faille afin d’acheter le produit **“Lightweight l33t leather jacket”** sans disposer du crédit requis.

**Identifiants fournis :**

* Utilisateur : `wiener`
* Mot de passe : `peter`

**Analyse du comportement de l’application**

*   Lorsqu’un utilisateur tente de payer un article sans disposer d’un crédit suffisant, l’application renvoie l’erreur suivante :

    ```bash
    ?err=INSUFFICIENT_FUNDS
    Not enough store credit for this purchase
    ```

<figure><img src="../../.gitbook/assets/{EDD9DFB2-C9C5-4749-BA7A-450153B99568}.png" alt=""><figcaption></figcaption></figure>

Cependant, la confirmation de commande repose uniquement sur l’accès à l’URL suivante :

```bash
/cart/order-confirmation?order-confirmed=true
```

* Cette page ne vérifie pas si le paiement a réellement été effectué ou si le solde était suffisant.

<figure><img src="../../.gitbook/assets/{79F90F1B-431F-46CF-9A26-1353CD8B498D}.png" alt=""><figcaption></figcaption></figure>

**Exploitation de la faille**

1. Ajouter au panier un article dont le prix est de **1337 €** (par exemple la veste ciblée).

<figure><img src="../../.gitbook/assets/{AF4B9004-5F2B-4C13-BBC9-86CC57C00665}.png" alt=""><figcaption></figcaption></figure>

Ne pas finaliser le paiement normalement (ce qui échoue à cause du manque de crédit).

Accéder directement, via une requête **GET**, à l’URL suivante :

`/cart/order-confirmation?order-confirmed=true`

* L’application valide alors la commande sans effectuer de contrôle supplémentaire.

<figure><img src="../../.gitbook/assets/{E599D805-FED4-425A-8145-90899B7F8C79}.png" alt=""><figcaption></figcaption></figure>
