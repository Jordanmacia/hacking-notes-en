---
icon: folder-tree
---

# Validation du début du chemin – Traversée de répertoires

### File path traversal, validation of start of path

{% embed url="https://portswigger.net/web-security/file-path-traversal/lab-validate-start-of-path" %}

L’application transmet le chemin complet du fichier via un paramètre de requête et vérifie uniquement que ce chemin **commence** par le dossier attendu. Cette validation est insuffisante : en ajoutant des séquences de traversée _après_ le préfixe autorisé, il est possible d’accéder à des fichiers arbitraires.

#### **Analyse**

Le paramètre _filename_ inclut directement un chemin absolu, par exemple :

```bash
/var/www/images
```

<figure><img src="../../.gitbook/assets/image (254).png" alt=""><figcaption></figcaption></figure>

Si l’on tente une traversée classique :

```bash
../../../../../etc/passwd
```

l’application la bloque.

Mais si on fournit **le chemin attendu**, suivi de séquences `../` pour en sortir, la validation échoue à détecter l'évasion :

Comme le chemin commence bien par `/var/www/images/`, la vérification est satisfaite, mais la résolution finale pointe en réalité vers `/etc/passwd`.

```bash
/var/www/images/../../../../../etc/passwd
```

<figure><img src="../../.gitbook/assets/image (255).png" alt=""><figcaption></figcaption></figure>
