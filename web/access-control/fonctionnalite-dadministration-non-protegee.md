---
icon: user-lock
---

# Fonctionnalité d’administration non protégée

### Unprotected admin functionality

{% embed url="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality" %}

Ce labo expose un panneau d’administration accessible sans aucune forme de contrôle d’accès.

#### Objectif

Supprimer l’utilisateur **carlos** via l’interface d’administration.

#### Analyse

En lançant une exploration de répertoires, par exemple avec **gobuster**, on peut identifier des chemins cachés :

{% code overflow="wrap" %}
```bash
gobuster dir -u https://0a7a004004ed1cdf8016bc3f0056007f.web-security-academy.net/ -w /usr/share/SecLists/Discovery/Web-Content/common.txt -t 50
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (259).png" alt="" width="495"><figcaption></figcaption></figure>

Le fichier **robots.txt** révèle une URL sensible pointant vers le panneau d’administration :\
`/administrator-panel`

<figure><img src="../../.gitbook/assets/image (258).png" alt=""><figcaption></figcaption></figure>

En accédant directement à cette interface non protégée, il est possible de gérer les utilisateurs.\
Il suffit alors de sélectionner l’utilisateur **carlos** et de le supprimer.
