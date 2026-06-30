---
icon: shield-halved
---

# Scan Nessus (réseau et système)

## **Scan avec Nessus :**

{% hint style="info" %}
Nessus est un outil puissant d'analyse de vulnérabilités qui permet d'effectuer des scans approfondis pour détecter les failles de sécurité au sein d'un réseau ou d'une infrastructure informatique.
{% endhint %}

{% embed url="https://www.tenable.com/downloads/nessus?loginAttempted=true" %}

* **Port d'écoute** : Le scan Nessus sera stocké sur `127.0.0.1:8834`.

<figure><img src="../.gitbook/assets/image (2913).png" alt=""><figcaption></figcaption></figure>

* **Options de Scan** :

Nessus propose une large gamme d'options de scan configurables, permettant de cibler spécifiquement les vulnérabilités présentes sur les hôtes, les services, les applications ou même les systèmes d'exploitation. Ces options peuvent être ajustées selon les besoins du test d'intrusion ou de l'audit de sécurité.

<figure><img src="../.gitbook/assets/image (2914).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2915).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2917).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2918).png" alt=""><figcaption></figcaption></figure>

### Exporter les Résultats vers Metasploit

Une fois que le scan Nessus est terminé, il est possible d'exporter les résultats pour les analyser et les exploiter dans Metasploit, un framework populaire pour l'exploitation de vulnérabilités.

<figure><img src="../.gitbook/assets/image (2919).png" alt=""><figcaption></figcaption></figure>

Pour exporter le scan Nessus vers Metasploit, suivez ces étapes :

* **Exporter le scan :** Enregistrez le fichier de résultats du scan Nessus (généralement sous format `.nessus`).
* **Importer dans Metasploit :** Utilisez la commande suivante pour importer le fichier Nessus dans la base de données de Metasploit :

```bash
db_import /home/jordan/Desktop/scan.nessus
```

**Visualiser les informations des hôtes :** Une fois les résultats importés, vous pouvez obtenir des informations sur les hôtes scannés avec la commande suivante :

```
host 
```

<figure><img src="../.gitbook/assets/image (617).png" alt=""><figcaption></figcaption></figure>

**Lister les services détectés :** Pour afficher les services vulnérables trouvés sur les hôtes, utilisez la commande :

```
services
```

<figure><img src="../.gitbook/assets/image (618).png" alt=""><figcaption></figcaption></figure>

**Consulter les vulnérabilités :** Vous pouvez lister toutes les vulnérabilités découvertes à l'aide de la commande :

```
vulnerabilities
```

<figure><img src="../.gitbook/assets/image (619).png" alt=""><figcaption></figcaption></figure>

**Filtrer les vulnérabilités par port spécifique :** Pour rechercher des vulnérabilités sur un port particulier (par exemple, le port 445 pour SMB), utilisez la commande :

<pre class="language-bash"><code class="lang-bash"><strong>vulns -p 445
</strong></code></pre>

<figure><img src="../.gitbook/assets/image (620).png" alt=""><figcaption></figcaption></figure>
