---
icon: terminal
---

# Sudo (journalctl) - Élévation de privilèges Linux

## Exploitation de journalctl :

{% hint style="info" %}
Nous avons trouvé un script, `server-stats.sh`, dans le répertoire `/bin`. Ce script est configuré pour exécuter la commande `/usr/bin/journalctl` avec des privilèges sudo. Cela signifie que nous pouvons exploiter cette commande pour obtenir des privilèges root
{% endhint %}

<figure><img src="../../.gitbook/assets/image (1141).png" alt=""><figcaption></figcaption></figure>

**Recherche de Vulnérabilité dans GTFOBins :**

* En consultant GTFOBins, nous découvrons que `journalctl` peut être utilisé pour élever des privilèges en lançant une commande shell.

{% embed url="https://gtfobins.github.io/gtfobins/journalctl/" %}

<figure><img src="../../.gitbook/assets/{8538B02D-B4A2-4564-8B19-6F13D68A4D62}.png" alt=""><figcaption></figcaption></figure>

**Conditions d’Exécution :**

Pour déclencher cette exploitation, il faut restreindre la taille de la fenêtre de terminal afin d'activer le mode de pagination `less` dans `journalctl`. Ce mode permet d'exécuter des commandes shell via `!`.

```bash
/usr/bin/sudo /usr/bin/journalctl -n5 -unostromo.service
```

<figure><img src="../../.gitbook/assets/image (1142).png" alt=""><figcaption></figcaption></figure>

Une fois dans le mode `less`, entre la commande suivante pour obtenir un shell root :

```bash
!/bin/sh
```

<figure><img src="../../.gitbook/assets/image (1143).png" alt=""><figcaption></figcaption></figure>
