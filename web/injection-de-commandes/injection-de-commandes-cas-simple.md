---
icon: terminal
---

# Injection de commandes, cas simple

### OS command injection

{% embed url="https://portswigger.net/web-security/os-command-injection/lab-simple" %}

Ce laboratoire présente une vulnérabilité d’injection de commandes système dans l’outil de vérification de stock d’un produit.\
L’application exécute une commande shell qui inclut les identifiants de produit et de magasin fournis par l’utilisateur, puis renvoie directement la sortie brute de cette commande dans la réponse.

L’objectif du lab est d’exécuter la commande **whoami** afin d’identifier le nom de l’utilisateur courant.

Nous constatons que, sous Linux, lorsque l’on saisit une commande comme :

```bash
pwd
```

il est possible d’enchaîner plusieurs commandes en utilisant un point-virgule :

```bash
pwd;whoami
```

<figure><img src="../../.gitbook/assets/image (308).png" alt="" width="563"><figcaption></figcaption></figure>

Dans ce cas précis, deux paramètres sont transmis.

<figure><img src="../../.gitbook/assets/image (309).png" alt="" width="563"><figcaption></figcaption></figure>

Si l’on insère un **;** dans l’un ou l’autre, on peut exécuter une commande arbitraire, car le backend utilise une fonction du type **system**.

Exemple :

```bash
productId=1&storeId=1;ls -l
```

<figure><img src="../../.gitbook/assets/image (310).png" alt=""><figcaption></figcaption></figure>
