---
description: >-
  Cap HackTheBox Easy Linux machine writeup covering Insecure Directory Object Reference (IDOR), information leakage, and abusing Capabilities (Python3.8) [privilege escalation], with practical commands, foothold analysis, and privilege escalation notes.
icon: linux
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---
# Cap HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/Cap" %}

{% hint style="warning" %}
Skills:

* Insecure Directory Object Reference (IDOR)
* Information Leakage
* Abusing Capabilities (Python3.8) \[Privilege Escalation]
{% endhint %}

## Reconnaissance

**Création de l'espace de travail :**

Nous établirons notre espace de travail en créant trois dossiers pour stocker les contenus importants, les exploits et les résultats de la reconnaissance à l'aide de Nmap.

<figure><img src="../../../.gitbook/assets/image (2635).png" alt="" width="563"><figcaption></figcaption></figure>

**Vérification de la Connectivité VPN**

Vérification de la connexion VPN pour assurer une communication stable avec la machine cible.

<figure><img src="../../../.gitbook/assets/image (2636).png" alt="" width="563"><figcaption></figcaption></figure>

**Recherche des ports ouverts avec Nmap :**

Exploration des ports ouverts et exportation dans le fichier "allPorts" dans le répertoire Nmap:

```bash
nmap -p- --open -sS -n -Pn -vvv --min-rate 5000 10.10.10.245 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (2638).png" alt=""><figcaption></figcaption></figure>

**Analyse des ports ouverts avec extractPorts:**

Utilisation de la fonction extractPorts pour afficher de manière synthétique les ports ouverts et les copier dans le clipboard (21,22,80)

<figure><img src="../../../.gitbook/assets/image (2639).png" alt=""><figcaption></figcaption></figure>

#### Scan de la version des ports avec Nmap:

Utilisation de Nmap pour scanner la version des ports et extraction des informations dans le fichier "targeted" :

```bash
nmap -sCV -p21,22,80 10.10.10.245 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (2640).png" alt=""><figcaption></figcaption></figure>

### Port 80 - HTTP

<figure><img src="../../../.gitbook/assets/image (2641).png" alt=""><figcaption></figcaption></figure>

Nous accédons au service HTTP et découvrons une section intitulée **Security Snapshot**. Cette section permet de créer et de télécharger des fichiers **pcap** contenant des logs du système.

<figure><img src="../../../.gitbook/assets/image (2642).png" alt=""><figcaption></figcaption></figure>

## Vulnerability IDOR

**Observation initiale**

Après analyse des fichiers **pcap** avec Wireshark, aucun contenu directement exploitable n'est trouvé.

<figure><img src="../../../.gitbook/assets/image (2643).png" alt=""><figcaption></figcaption></figure>

Cependant, nous remarquons qu'à chaque téléchargement d'un fichier, un **snapshot** est créé. L'URL correspondante contient un paramètre indiquant l'identifiant du snapshot, par exemple : `snapshot_data=2`.

<figure><img src="../../../.gitbook/assets/image (2644).png" alt=""><figcaption></figcaption></figure>

En modifiant manuellement le paramètre de l'URL pour accéder au snapshot 0, nous obtenons un fichier contenant des informations sensibles.

### **Analyse avec Wireshark**

En examinant les trames du fichier **pcap**, nous identifions les crédentials d'un utilisateur :

* username: `nathan`
* password: `Buck3tH4TF0RM3!`

<figure><img src="../../../.gitbook/assets/image (2645).png" alt=""><figcaption></figcaption></figure>

#### Exploitation des crédentials

**Accès FTP**

Nous utilisons les crédentials pour nous connecter au service FTP :

Connexion réussie. Nous récupérons le fichier **user.txt** contenant la première flag.

<figure><img src="../../../.gitbook/assets/image (2646).png" alt=""><figcaption></figcaption></figure>

**Accès SSH**

En testant les mêmes crédentials pour une connexion SSH, nous obtenons un accès complet :

```bash
ssh nathan@10.10.10.245
Buck3tH4TF0RM3!
```

<figure><img src="../../../.gitbook/assets/image (2647).png" alt=""><figcaption></figcaption></figure>

## Privilege Escalation

### Vulnerability Capabilites Python3.8

#### Filtrage des **Capabilities**:

Si nous filtrons par les capacités, Python 3.8 apparaît :

```bash
getcap -r / 2>/dev/null
```

<figure><img src="../../../.gitbook/assets/image (890).png" alt="" width="554"><figcaption></figcaption></figure>

Nous utilisons le site web [gtfobins](https://gtfobins.github.io/#+capabilities) pour obtenir de l'aide.

```bash
python3.8 -c 'import os; os.setuid(0); os.system("/bin/sh")'
```

<figure><img src="../../../.gitbook/assets/image (891).png" alt=""><figcaption></figcaption></figure>

### Flag root.txt :)

<figure><img src="../../../.gitbook/assets/image (892).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (893).png" alt="" width="482"><figcaption></figcaption></figure>
