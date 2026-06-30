---
icon: route
---

# Détournement du PATH (tar) - Élévation de privilèges Linux

**Recherche de Binaires avec Permissions SUID**

```bash
find / -perm -4000 2>/dev/null
```

Résultat : Un fichier binaire intéressant a été trouvé :\
\&#xNAN;**`/usr/bin/pandora_backup`**.

<figure><img src="../../.gitbook/assets/image (974).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (975).png" alt=""><figcaption></figcaption></figure>

**Analyse du Binaire avec `ltrace`**

Pour comprendre le fonctionnement du binaire, nous avons utilisé **`ltrace`** (un outil de traçage des appels systèmes) pour observer les appels système effectués par ce binaire :

```bash
ltrace /usr/bin/pandora_backup
```

Cela nous a permis de constater que le binaire exécutait la commande **`tar`** sans utiliser de chemin absolu pour l'exécutable, ce qui crée une vulnérabilité potentielle. En d'autres termes, si nous modifions notre **`PATH`** pour inclure un répertoire contenant un exécutable malveillant appelé `tar`, celui-ci serait exécuté à la place de l'original.

<figure><img src="../../.gitbook/assets/image (977).png" alt=""><figcaption></figcaption></figure>

**Exploitation via détournement du PATH**

**Création d’un fichier `tar` malveillant :** Nous avons créé un fichier nommé `tar` dans le répertoire `/tmp/` avec les permissions d'exécution **SUID**. Ce fichier contient une commande pour ouvrir un shell bash avec des privilèges élevés :

```bash
chmod 4777 /bin/bash
```

**Modification de la variable `PATH` :** Pour forcer le système à utiliser notre version malveillante de `tar`, nous avons modifié la variable `PATH` de manière à prioriser le répertoire `/tmp/`

```bash
export PATH=/tmp/:$PATH
```

<figure><img src="../../.gitbook/assets/image (978).png" alt=""><figcaption></figcaption></figure>

**Exécution du binaire vulnérable :** Après avoir modifié le `PATH`, nous avons exécuté le binaire **`pandora_backup`** :

<figure><img src="../../.gitbook/assets/image (979).png" alt=""><figcaption></figcaption></figure>

Grâce à l'exécution de notre version modifiée de `tar`, un shell Bash avec des privilèges élevés a été ouvert, nous donnant ainsi l'accès `root`.
