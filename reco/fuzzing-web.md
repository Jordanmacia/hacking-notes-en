---
icon: folder-open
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

# Fuzzing Web

{% hint style="info" %}
Il existe de nombreux outils et méthodes pour découvrir des répertoires et des fichiers sur des sites web, que ce soit en ligne de commande ou via des ressources en ligne. Voici les principales approches et les outils les plus utiles :
{% endhint %}

## Gobuster:

> Gobuster est un outil rapide et efficace pour effectuer des attaques par force brute sur les répertoires et les fichiers d’un site web.

### **Uniquement Répertoires :**

```bash
gobuster dir -u http://website.com/ -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt -t 100
```

* **-u** : URL du site cible.
* **-w** : Chemin du fichier contenant la liste de mots-clés (wordlist).
* **-t** : Nombre de threads utilisés pour la recherche.

### **Fichiers avec extensions spécifiques :**

```bash
gobuster dir -u http://website.com/ -w /usr/share/SecLists/Discovery/Web-Content/quickhits.txt -t 100 -x html,php,txt
```

* **-x** : Spécifie les extensions à rechercher.

### **Ajouter des filtres spécifiques aux réponses :**

* **-hh** : Filtre par taille du corps en octets.
* **-hc** : Exclut les réponses avec des codes de statut spécifiques (par exemple, 404).

<figure><img src="../.gitbook/assets/image (1080).png" alt=""><figcaption></figcaption></figure>

## Wfuzz:

> Wfuzz permet d'effectuer des recherches avancées et configurables via des attaques par force brute, que ce soit pour les répertoires ou les paramètres dans les URL.

### **Uniquement Répertoires :**

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt http://website.com/FUZZ
```

* **-c** : Affiche la sortie en couleur.
* **FUZZ** : Indique l'endroit où les mots-clés seront injectés.

### **Fichiers avec extensions spécifiques :**

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/Web-Content/quickhits.tx -z list,html-txt-php http://website.com/
```

* **-z** : Définit des extensions supplémentaires à utiliser dans la recherche (list permet de définir plusieurs extensions).

### **Valeurs de paramètres dynamiques (`?product_id=`) :**

```bash
wfuzz -c -t 100 -z range,1-200000 'http://website.com/shop/buy/detail?product_id=FUZZ'
```

* **-z range,1-200000** : Effectue une attaque par force brute avec une plage de nombres de 1 à 200 000.

<figure><img src="../.gitbook/assets/image (1079).png" alt=""><figcaption></figcaption></figure>

## **Méthodes supplémentaires:**

### Phonebook:

> Si vous préférez des méthodes visuelles, vous pouvez utiliser des outils en ligne comme **Phonebook** pour rechercher des répertoires liés à un domaine spécifique.
