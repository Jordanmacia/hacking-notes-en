---
icon: key
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Démarrer Linux sans mot de passe

{% hint style="info" %}
La commande **`rw init=/bin/bash`** permet un démarrage sans mot de passe sur un système Linux dans des situations spécifiques, comme la perte de mots de passe. Toutefois, il est important de noter que cette méthode ne fonctionne pas sur un disque chiffré, en raison des mécanismes de sécurité associés. Lorsque le disque est chiffré, cette approche ne permet pas d'accéder au système sans authentification.
{% endhint %}

<figure><img src="../.gitbook/assets/Pasted image 20231113230147.png" alt=""><figcaption></figcaption></figure>
