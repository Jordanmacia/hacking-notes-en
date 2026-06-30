---
icon: lightbulb
---

# Vulnérabilité logique de haut niveau

### High-level logic vulnerability

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-high-level" %}

**Description du laboratoire**

Ce laboratoire ne valide pas correctement les données fournies par l’utilisateur. Il est possible d’exploiter une faille logique dans le processus d’achat afin de modifier le prix final des articles.\
L’objectif est d’acheter la **“Lightweight l33t leather jacket”** à un prix non prévu par l’application.

Identifiants fournis :

* **Utilisateur** : wiener
* **Mot de passe** : peter

**Analyse du fonctionnement du panier**

Lorsqu’un produit est ajouté au panier, la requête envoyée ressemble à ceci :

```bash
productId=1&redir=PRODUCT&quantity=1
```

Le paramètre `quantity` est directement contrôlé par le client et n’est pas correctement vérifié côté serveur.

**Exploitation de la faille logique**

Si l’on modifie la quantité en utilisant une valeur négative, par exemple :

```bash
productId=1&redir=PRODUCT&quantity=-1
```

Le montant total du panier diminue, ce qui génère un prix négatif (par exemple **-1337 $**).

<figure><img src="../../.gitbook/assets/image (216).png" alt=""><figcaption></figcaption></figure>

Cependant, lors de la validation du panier, l’application bloque ce cas avec le message :

> _Cart total price cannot be less than zero_

<figure><img src="../../.gitbook/assets/image (217).png" alt=""><figcaption></figcaption></figure>

**Contournement de la restriction**

Pour exploiter malgré tout la vulnérabilité :

Ajouter la **veste cible** avec une quantité valide :

```bash
productId=1&redir=PRODUCT&quantity=1
```

Ajouter ensuite un autre produit avec une quantité négative afin de réduire le total :

```bash
productId=2&redir=PRODUCT&quantity=-100
```

Cela permet d’obtenir un total fortement négatif (par exemple **-6241.00 $**).

<figure><img src="../../.gitbook/assets/image (218).png" alt=""><figcaption></figcaption></figure>

Ajuster la quantité négative (par exemple `-17`) afin que le total final reste **positif**, mais très faible (inférieur à 100 $).

<figure><img src="../../.gitbook/assets/image (220).png" alt=""><figcaption></figcaption></figure>
