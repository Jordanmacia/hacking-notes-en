---
icon: folder-tree
---

# Bypass avec octet nul et validation d’extension

### File path traversal, validation of file extension with null byte bypass

{% embed url="https://portswigger.net/web-security/file-path-traversal/lab-validate-file-extension-null-byte-bypass" %}

Ce laboratoire présente une vulnérabilité de _path traversal_ lors de l'affichage des images produits.\
L’application vérifie que le nom de fichier fourni se termine bien par l’extension attendue.

L’objectif est de lire le contenu du fichier **/etc/passwd**.

#### **Analyse**

Si l’on fournit directement le chemin

```bash
../../../../etc/passwd
```

l’application retourne une erreur, car elle exige que le fichier possède l’extension **.jpg**.

Dans les anciennes versions de PHP (avant **5.3.4**), il était possible d’exploiter un **octet nul (%00)** pour contourner cette validation :\
le moteur PHP arrêtait la lecture du nom de fichier au niveau du null byte, tandis que l’application continuait d’y voir une extension valide.

<figure><img src="../../.gitbook/assets/image (256).png" alt=""><figcaption></figcaption></figure>

#### **Payload**

On ajoute donc un null byte avant l’extension :

```bash
%00.jpg
```

Le navigateur interprète toujours « .jpg », mais PHP s’arrête à « /etc/passwd », ce qui permet de lire le fichier sensible.

```bash
../../../../etc/passwd%00.jpg
```

<figure><img src="../../.gitbook/assets/image (257).png" alt=""><figcaption></figcaption></figure>
