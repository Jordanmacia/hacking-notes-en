---
icon: floppy-disk
---

# NFS Service (site\_backups)

Pour lister les fichiers avec `mount` :

```bash
showmount -e 10.10.10.180
```

On observe un `/site_backups` qui peut être vu par tout le monde.

<figure><img src="../../.gitbook/assets/image (1275).png" alt="" width="563"><figcaption></figcaption></figure>

Pour importer ce fichier, il faut créer un répertoire et monter sur notre machine comme suit :

```bash
mkdir /mnt/mounted_files

mount -t nfs 10.10.10.180:/site_backups /mnt/mounted_files
```

<figure><img src="../../.gitbook/assets/image (1276).png" alt=""><figcaption></figcaption></figure>

Avec `tree`, nous allons lister tous les dossiers de la monture pour avoir une idée :

```
tree -L 2
```

Nous voyons un dossier `.config` de configuration et `sdf` de la base de données Umbraco (un CMS) du port 80.

<figure><img src="../../.gitbook/assets/image (1278).png" alt=""><figcaption></figcaption></figure>

Le fichier `.conf` ne contient rien d'intéressant, et le `umbraco.sdf` est un fichier binaire.

<figure><img src="../../.gitbook/assets/image (1279).png" alt=""><figcaption></figcaption></figure>

Nous allons utiliser `strings` pour afficher les caractères visibles et les mettre dans notre répertoire pour une analyse détaillée :

```bash
strings Umbraco.sdf > /home/jordan/Desktop/htb/remote/content/output
```

Nous trouvons des mots de passe "admin" et un utilisateur "smith".

<figure><img src="../../.gitbook/assets/image (1281).png" alt=""><figcaption></figcaption></figure>
