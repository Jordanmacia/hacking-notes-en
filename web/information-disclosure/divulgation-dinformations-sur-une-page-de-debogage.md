---
icon: eye
---

# Divulgation d’informations sur une page de débogage

### Information disclosure on debug page

{% embed url="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-on-debug-page" %}

**Description du laboratoire**

Ce laboratoire contient une page de débogage qui divulgue des informations sensibles sur l’application.\
L’objectif est d’identifier et de soumettre la variable d’environnement **SECRET\_KEY**.

**Observation initiale**

En interceptant les requêtes HTTP, on constate l’envoi d’une requête **GET** contenant un paramètre lié à une _socket key_.\
Cela indique la présence de mécanismes de débogage ou de diagnostic exposés.

**Analyse avec Burp Suite**

* En explorant le **Site Map** de Burp Suite, une page sensible est identifiée.
* Une page **phpinfo** est accessible, ce qui constitue une fuite d’informations critique.

<figure><img src="../../.gitbook/assets/image (197).png" alt=""><figcaption></figcaption></figure>

**Ressource vulnérable**

Chemin identifié :

```bash
/cgi-bin/phpinfo.php
```

Cette page affiche la configuration complète de PHP, y compris les variables d’environnement.

**Donnée sensible divulguée**

Sur la page `phpinfo.php`, la variable suivante est exposée :

* **SECRET\_KEY** :

<figure><img src="../../.gitbook/assets/image (198).png" alt=""><figcaption></figcaption></figure>
