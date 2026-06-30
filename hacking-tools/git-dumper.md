---
icon: code-branch
---

# Git-Dumper

{% hint style="info" %}
GitDumper est un outil utilisé pour extraire des informations sensibles à partir de dépôts Git publics. Il permet de récupérer des fichiers historiques (comme des mots de passe, des clés API ou d'autres données confidentielles) qui ont été accidentellement poussés sur un dépôt Git, même après avoir été supprimés.
{% endhint %}

Nous découvrons le répertoire `.git`, ce qui pourrait indiquer un dépôt Git exposé.

<figure><img src="../.gitbook/assets/image (2602).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2603).png" alt=""><figcaption></figcaption></figure>

### **Extraction de Fichiers avec Git-Dumper**

Nous utilisons l'outil `git-dumper` pour extraire les fichiers du répertoire `.git` et les analyser :

```git
git-dumper http://dev.linkvortex.htb/.git .git
```

<figure><img src="../.gitbook/assets/image (2604).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2605).png" alt=""><figcaption></figcaption></figure>
