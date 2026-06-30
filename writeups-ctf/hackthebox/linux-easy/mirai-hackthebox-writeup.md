---
description: >-
  Mirai HackTheBox Easy Linux machine writeup covering Identifying an IoT device and Forensic file recovery, with practical commands, foothold analysis, and privilege escalation notes.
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
# Mirai HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/64" %}

{% hint style="warning" %}
**Skills:**

* Identifying an IoT device
* Forensic file recovery
{% endhint %}

## Reconnaissance:

**Création de l'espace de travail :**

Nous établirons notre espace de travail en créant trois dossiers pour stocker les contenus importants, les exploits et les résultats de la reconnaissance à l'aide de Nmap.

<figure><img src="../../../.gitbook/assets/image (982).png" alt=""><figcaption></figcaption></figure>

**Vérification de la Connectivité VPN**

Vérification de la connexion VPN pour assurer une communication stable avec la machine cible.

<figure><img src="../../../.gitbook/assets/image (983).png" alt=""><figcaption></figcaption></figure>

**Recherche des ports ouverts avec Nmap :**

Exploration des ports ouverts et exportation dans le fichier "allPorts" dans le répertoire Nmap:

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 10.10.10.48 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (984).png" alt=""><figcaption></figcaption></figure>

**Analyse des ports ouverts avec extractPorts:**

Utilisation de la fonction extractPorts pour afficher de manière synthétique les ports ouverts et les copier dans le clipboard (22,53,80,1178,32400,32469)

<figure><img src="../../../.gitbook/assets/image (985).png" alt="" width="563"><figcaption></figcaption></figure>

Scan de la version des ports avec Nmap:

Utilisation de Nmap pour scanner la version des ports et extraction des informations dans le fichier "targeted" :

```bash
nmap -sCV -p22,53,80,1178,32400,32469 10.10.10.48 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (986).png" alt=""><figcaption></figcaption></figure>

## Port 80 - Pi-hole

Lors de l'analyse du port 80, l'outil Wappalyzer ne révèle aucune information significative.

<figure><img src="../../../.gitbook/assets/image (987).png" alt=""><figcaption></figcaption></figure>

Cependant, après avoir effectué un peu de fuzzing, nous découvrons un répertoire "`admin`" associé à Pi-hole, contenant un panneau de connexion.

<figure><img src="../../../.gitbook/assets/image (988).png" alt=""><figcaption></figcaption></figure>

Nous recherchons alors des identifiants par défaut sur Internet et trouvons les informations suivantes :

* **Utilisateur :** pi
* **Mot de passe :** raspberry

<figure><img src="../../../.gitbook/assets/image (989).png" alt=""><figcaption></figcaption></figure>

Nous tentons de nous connecter via SSH, car le port 22 est ouvert :

```bash
ssh pi@10.10.10.48
```

La connexion est réussie.

<figure><img src="../../../.gitbook/assets/image (990).png" alt=""><figcaption></figcaption></figure>

### Flag user.txt

<figure><img src="../../../.gitbook/assets/image (992).png" alt="" width="563"><figcaption></figcaption></figure>

## **Privilege Escalation :**

**Groupe Sudo :** En vérifiant les groupes d'utilisateurs, nous constatons que l'utilisateur "pi" appartient au groupe sudo. Étant donné que nous connaissons déjà son mot de passe, nous pouvons obtenir les privilèges root.

```bash
id
```

<figure><img src="../../../.gitbook/assets/image (991).png" alt=""><figcaption></figcaption></figure>

Ensuite, nous exécutons `sudo su` et saisissons le mot de passe de l'utilisateur "pi" :

```bash
sudo su
```

### Flag root.txt

**Récupération du fichier root.txt :** L'attaquant nous informe qu'il a perdu le fichier `root.txt` et qu'il faut le chercher dans une sauvegarde sur une clé USB.

<figure><img src="../../../.gitbook/assets/image (993).png" alt=""><figcaption></figcaption></figure>

Nous procédons à une recherche des périphériques USB connectés et trouvons un disque `/dev/sdb`

```bash
df -h 
```

<figure><img src="../../../.gitbook/assets/image (994).png" alt="" width="563"><figcaption></figcaption></figure>

En tentant de lire directement ce disque, les données sont illisibles. Toutefois, après avoir utilisé la commande `strings`, nous parvenons à récupérer des informations lisibles à partir du périphérique :

<figure><img src="../../../.gitbook/assets/image (995).png" alt=""><figcaption></figcaption></figure>

```bash
strings /dev/sdb
```

<figure><img src="../../../.gitbook/assets/image (996).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (997).png" alt="" width="530"><figcaption></figcaption></figure>
