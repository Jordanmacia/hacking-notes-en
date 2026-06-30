---
icon: user-lock
---

# Processus multi-étapes sans contrôle d’accès

### Multi-step process with no access control on one step

{% embed url="https://portswigger.net/web-security/access-control/lab-multi-step-process-with-no-access-control-on-one-step" %}

Le laboratoire propose un panneau d’administration doté d’un processus en plusieurs étapes pour modifier le rôle d’un utilisateur. Ce flux contient une faille : une des étapes n’aplica aucun contrôle d’accès.\
Pour t’entraîner, il est possible d’examiner d’abord le panneau admin avec les identifiants **administrator:admin**.\
Pour résoudre le labo, il faut se connecter avec **wiener:peter** et exploiter l’étape vulnérable afin d’élever son propre rôle au niveau administrateur.

<figure><img src="../../.gitbook/assets/{C5BCF681-95C5-4A42-AD53-8EF6B1BD8161}.png" alt=""><figcaption></figcaption></figure>

### Analyse du processus

Le changement de rôle s’effectue en deux requêtes distinctes :

<figure><img src="../../.gitbook/assets/{3A702DFF-D0F5-4E3A-AC2C-EBC746E050D8}.png" alt=""><figcaption></figcaption></figure>

#### **Première étape : demande de mise à niveau**

```bash
username=carlos&action=upgrade
```

Avec la session de _wiener_, cette requête est refusée :\
Le serveur indique que l’utilisateur n’est pas autorisé.

<figure><img src="../../.gitbook/assets/{879095E1-6421-4D1C-AC1B-B11AA9766E79}.png" alt=""><figcaption></figcaption></figure>

#### **Deuxième étape : confirmation de l’action**

```bash
action=upgrade&confirmed=true&username=carlos
```

Cette seconde étape ne comporte **aucun contrôle d’accès**.\
En envoyant cette requête avec la cookie de session de _wiener_ :

<figure><img src="../../.gitbook/assets/{E6D8E9B1-FB0B-423E-98FB-8DBC382865A2}.png" alt=""><figcaption></figcaption></figure>

Le serveur répond **OK**, même si _wiener_ ne devrait pas avoir les droits nécessaires
