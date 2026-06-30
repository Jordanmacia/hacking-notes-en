---
icon: earth-europe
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

# Sous-domaines

{% hint style="info" %}
Il existe diverses techniques pour découvrir les sous-domaines associés à un site web. Ces techniques peuvent être exécutées à l'aide d'outils en ligne ou directement depuis la console, et varient en fonction des objectifs et des ressources disponibles. Voici plusieurs outils utilisables pour cette tâche, avec des exemples détaillés de commandes.
{% endhint %}

## Gobuster:

> Gobuster est un outil très populaire permettant de découvrir rapidement des sous-domaines en effectuant des requêtes DNS sur un site web. Il utilise une liste de mots pour tester différentes combinaisons de sous-domaines. Voici un exemple de son utilisation en ligne de commande :

```bash
gobuster vhost -u https://website.com --append-domain -w /usr/share/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -t 100
```

* **-u** : spécifie l'URL du site web cible.
* **-w** : définit le chemin du fichier de mots à utiliser pour tester les sous-domaines.
* **-t** : définit le nombre de threads (dans ce cas, 100), ce qui augmente la vitesse de recherche.
* \| grep -v "403" : ignore les réponses HTTP 403.

<figure><img src="../.gitbook/assets/image (1081).png" alt=""><figcaption></figcaption></figure>

## Wfuzz:

> Wfuzz est un autre outil de fuzzing qui permet de tester différents sous-domaines en exploitant les réponses HTTP. Pour rechercher des sous-domaines, utilisez la commande suivante :

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/DNS/subdomains-top1million-5000.txt -H "Host: FUZZ.website.com" https://website.com
```

* **-c** : active le mode coloré pour une meilleure lisibilité des résultats.
* **-t 20** : définit le nombre de threads simultanés (ici, 20) pour accélérer le processus.
* **-H "Host: FUZZ.website.com"** : remplace "FUZZ" par chaque valeur de la liste pour tester les sous-domaines possibles.
* **--hc=404** : ignore les réponses HTTP 404.

<figure><img src="../.gitbook/assets/image (1082).png" alt=""><figcaption></figcaption></figure>

## **Sublist3r**

> Sublist3r est un outil Python conçu pour énumérer les sous-domaines de sites Web en utilisant OSINT. Il utilise de nombreux moteurs de recherche tels que Google, Yahoo, Bing, Baidu et Ask, ainsi que d'autres sources comme Netcraft, Virustotal, ThreatCrowd, DNSdumpster et ReverseDNS1.

* **Sublist3r** : Outil pour l'énumération des sous-domaines, par exemple :\
  `sublist3r -d website.com`

<figure><img src="../.gitbook/assets/image (622).png" alt="" width="518"><figcaption></figcaption></figure>

## Google Dorks:

> Les Google Dorks sont des requêtes spéciales permettant d'utiliser Google pour trouver des informations spécifiques. Pour découvrir les sous-domaines d'un site web, vous pouvez utiliser la requête suivante :

```makefile
site:*.website.com
```

Cette commande affichera tous les sous-domaines indexés de **website.com** en utilisant l'index de Google. Cette technique est particulièrement utile pour obtenir rapidement une liste de sous-domaines accessibles publiquement.

<figure><img src="../.gitbook/assets/{AA38A940-2299-4F46-B65F-FC7056F8DA2A}.png" alt=""><figcaption></figcaption></figure>

## DNSDumpster:

> [DNSDumpster ](https://dnsdumpster.com/)est un outil en ligne gratuit utilisé pour collecter des informations sur le système de noms de domaine (DNS) d'un site web. Il est particulièrement utile dans le cadre des tests de pénétration (pentesting) pour obtenir des informations sur l'infrastructure réseau d'une organisation. Grâce à DNSDumpster, vous pouvez accéder aux détails des enregistrements DNS publics d'un domaine et découvrir des composants clés de l'infrastructure tels que :

* Les serveurs.
* Les sous-domaines.
* Les adresses IP associées.
* D'autres services réseau.

<figure><img src="../.gitbook/assets/{DBF2DD2D-392C-4C3E-AAD8-6F31141AFD5F}.png" alt=""><figcaption></figcaption></figure>

## **Phonebook :**

> Vous pouvez utiliser [**Phonebook** ](https://phonebook.cz/)pour rechercher directement des sous-domaines ou des domaines liés à une entreprise ou un site web. Ce service fournit des détails sur les ressources en ligne publiques de l'organisation cible.
