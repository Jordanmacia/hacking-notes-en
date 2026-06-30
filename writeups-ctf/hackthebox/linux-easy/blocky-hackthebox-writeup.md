---
description: >-
  Blocky HackTheBox Easy Linux machine writeup covering WordPress enumeration, information leakage, Analyzing a jar file - JD-Gui + SSH Access, and abusing Sudoers Privilege [privilege escalation], with practical commands, foothold analysis, and privilege escalation notes.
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
# Blocky HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/48" %}

{% hint style="warning" %}
**Skills:**

* WordPress Enumeration
* Information Leakage
* Analyzing a jar file - JD-Gui + SSH Access
* Abusing Sudoers Privilege \[Privilege Escalation]
{% endhint %}

## Reconnaissance

**Création de l'espace de travail :**

Nous établirons notre espace de travail en créant trois dossiers pour stocker les contenus importants, les exploits et les résultats de la reconnaissance à l'aide de Nmap.

<figure><img src="../../../.gitbook/assets/image (952).png" alt=""><figcaption></figcaption></figure>

**Vérification de la Connectivité VPN**

Vérification de la connexion VPN pour assurer une communication stable avec la machine cible.

<figure><img src="../../../.gitbook/assets/image (953).png" alt=""><figcaption></figcaption></figure>

**Recherche des ports ouverts avec Nmap :** Exploration des ports ouverts et exportation dans le fichier "allPorts" dans le répertoire Nmap :

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 10.10.10.37 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/{D8CC492B-5DFE-40C4-9CB5-074FECAB3AF3}.png" alt=""><figcaption></figcaption></figure>

**Analyse des ports ouverts avec extractport :** Utilisation de la fonction extractport pour afficher de manière synthétique les ports ouverts et les copier dans le presse-papiers. (21.22.80,25565)

<figure><img src="../../../.gitbook/assets/image (954).png" alt=""><figcaption></figcaption></figure>

**Scan de la version des ports avec Nmap :** Utilisation de Nmap pour scanner la version des ports et extraction des informations dans le fichier "targeted" :

```bash
nmap -sCV -p21,22,80,25565 10.10.10.37 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (955).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (956).png" alt=""><figcaption></figcaption></figure>

### Port 80

<figure><img src="../../../.gitbook/assets/{FFA085C0-2D66-45F3-9B65-AEC3E396A7E2}.png" alt=""><figcaption></figcaption></figure>

**Énumération des répertoires avec Gobuster :**

Nous utilisons **Gobuster** pour énumérer les répertoires sur le serveur web de la machine cible.

```bash
gobuster dir -u http://blocky.htb/ -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt -t 100
```

<figure><img src="../../../.gitbook/assets/image (957).png" alt=""><figcaption></figcaption></figure>

Nous découvrons un répertoire nommé **plugins**.

<figure><img src="../../../.gitbook/assets/image (958).png" alt=""><figcaption></figcaption></figure>

**Téléchargement et extraction du fichier BlockyCore.jar :**

Nous téléchargeons le fichier **BlockyCore.jar**, qui semble être un plugin personnalisé. Ensuite, nous extrayons son contenu.

```java
jar xf BlockyCore.jar
```

#### Décompilation du fichier BlockyCore.class

Dans le fichier extrait, nous trouvons un fichier **BlockyCore.class**. Nous le décompilons à l'aide de **javap** pour examiner son contenu

```bash
javap -c BlockyCore.class
```

Nous trouvons un ensemble de crédentiels pour la base de données :

* **localhost**
* **root**
* **8YsqfCTnvxAUeduzjNSXe22**

<figure><img src="../../../.gitbook/assets/image (959).png" alt=""><figcaption></figcaption></figure>

#### Accès à la base de données via PhpMyAdmin

En utilisant les informations d'identification extraites, nous nous connectons à **PhpMyAdmin** et découvrons une table dans la base de données contenant un utilisateur nommé **notch**.

<figure><img src="../../../.gitbook/assets/image (960).png" alt=""><figcaption></figcaption></figure>

**Connexion par SSH :**

Nous utilisons le mot de passe **`8YsqfCTnvxAUeduzjNSXe22`** pour l'utilisateur **notch** et réussissons à nous connecter.

<figure><img src="../../../.gitbook/assets/image (961).png" alt=""><figcaption></figcaption></figure>

### Flag User.txt

<figure><img src="../../../.gitbook/assets/image (962).png" alt=""><figcaption></figcaption></figure>

## Privilege Escalation

Nous remarquons que l'utilisateur appartient au groupe **sudo**, ce qui nous permet d'utiliser **sudo** pour élever nos privilèges

<figure><img src="../../../.gitbook/assets/image (963).png" alt=""><figcaption></figcaption></figure>

**Exécution de la commande sudo su :**\
Nous exécutons la commande suivante pour obtenir un shell root :

```bash
sudo su
8YsqfCTnvxAUeduzjNSXe22
```

### Flag root.txt : )

<figure><img src="../../../.gitbook/assets/image (964).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/{395319FC-ACD2-4902-B2FA-A831B9E272FE}.png" alt="" width="516"><figcaption></figcaption></figure>
