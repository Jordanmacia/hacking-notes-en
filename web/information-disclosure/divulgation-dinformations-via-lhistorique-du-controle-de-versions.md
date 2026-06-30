---
icon: eye
---

# Divulgation d’informations via l’historique du contrôle de versions

### Information disclosure in version control history

{% embed url="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-in-version-control-history" %}

**Description du laboratoire**

Ce laboratoire expose des informations sensibles à travers l’historique d’un dépôt de contrôle de versions.\
L’objectif est de récupérer le mot de passe de l’utilisateur **administrator**, puis de se connecter avec ce compte afin de supprimer l’utilisateur **carlos**.

**Analyse initiale**

En explorant l’application, on constate la présence d’un répertoire **`.git`** accessible directement depuis le serveur web.

<figure><img src="../../.gitbook/assets/image (207).png" alt=""><figcaption></figcaption></figure>

Cela indique que le dépôt Git complet est exposé publiquement, ce qui permet potentiellement de récupérer le code source et l’historique des modifications.

{% embed url="https://github.com/arthaud/git-dumper" %}

**Exploitation**

**Extraction du dépôt Git**\
On utilise l’outil _git-dumper_ pour télécharger le contenu du répertoire `.git` exposé :

```bash
git-dumper https://0a7800030384626580b39ee5001e00b1.web-security-academy.net/.git .git
```

<figure><img src="../../.gitbook/assets/image (208).png" alt=""><figcaption></figcaption></figure>

**Analyse de l’historique des commits**\
Une fois le dépôt reconstruit localement, on consulte l’historique des commits :

```bash
git log
```

L’analyse révèle qu’un commit contient la suppression d’un mot de passe administrateur.

<figure><img src="../../.gitbook/assets/image (209).png" alt=""><figcaption></figcaption></figure>

**Inspection des différences**\
On examine le contenu exact de ce commit afin d’identifier les informations supprimées :

```bash
git log -p ab875bcd9cf3ea84ad6af9471521aea4c3a1852d
```

Les différences affichées permettent de retrouver le mot de passe de l’utilisateur **administrator**.

* q0b3xu3ko6pqcqdjofrq

<figure><img src="../../.gitbook/assets/image (210).png" alt=""><figcaption></figcaption></figure>
