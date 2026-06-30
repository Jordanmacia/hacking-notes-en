---
description: >-
  Keeper HackTheBox Easy Linux machine writeup covering abusing Request Tracker, information leakage, and Obtaining KeePass password through memory dump [privilege escalation], with practical commands, foothold analysis, and privilege escalation notes.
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
# Keeper HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/Keeper" %}

{% hint style="warning" %}
**Skills:**

* Abusing Request Tracker
* Information Leakage
* Obtaining KeePass password through memory dump \[Privilege Escalation]
{% endhint %}

## Reconaisssance

**Création de l'espace de travail :**

Nous établirons notre espace de travail en créant trois dossiers pour stocker les contenus importants, les exploits et les résultats de la reconnaissance à l'aide de Nmap.

<figure><img src="../../../.gitbook/assets/image (2858).png" alt="" width="563"><figcaption></figcaption></figure>

**Vérification de la Connectivité VPN**\
Vérification de la connexion VPN pour assurer une communication stable avec la machine cible.

<figure><img src="../../../.gitbook/assets/image (2859).png" alt="" width="563"><figcaption></figcaption></figure>

**Recherche des ports ouverts avec Nmap : 22,80**

```bash
nmap -p- --open -n -Pn -vvv --min-rate 5000 10.10.11.227 -oG allPorts 
```

<figure><img src="../../../.gitbook/assets/image (2860).png" alt=""><figcaption></figcaption></figure>

**Scan de la version des ports avec Nmap :** Utilisation de Nmap pour scanner la version des ports et extraction des informations dans le fichier "targeted" :

```bash
nmap -sCV -p22,80 10.10.11.227 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (2861).png" alt=""><figcaption></figcaption></figure>

### Port 80

Nous découvrons le domaine **keeper.htb** et un sous-domaine **tickets.keeper.htb**.

<figure><img src="../../../.gitbook/assets/image (2862).png" alt=""><figcaption></figcaption></figure>

Nous les ajoutons au fichier `/etc/hosts` :

<figure><img src="../../../.gitbook/assets/image (2863).png" alt=""><figcaption></figcaption></figure>

## Request Tracker CMS

En visitant **tickets.keeper.htb**, nous trouvons un panneau d'administration.

<figure><img src="../../../.gitbook/assets/image (2864).png" alt=""><figcaption></figcaption></figure>

Nous testons les identifiants par défaut de **Request Tracker** :

```plaintext
Username: root  
Password: password  
```

<figure><img src="../../../.gitbook/assets/image (2865).png" alt=""><figcaption></figcaption></figure>

Connexion réussie !

<figure><img src="../../../.gitbook/assets/image (2866).png" alt=""><figcaption></figcaption></figure>

Dans la section **Admin → Users**, nous trouvons un compte utilisateur :

* User: Inorgaard@keeper.htb
* Password: Welcome2023!

<figure><img src="../../../.gitbook/assets/image (2867).png" alt=""><figcaption></figcaption></figure>

#### Connexion SSH

Nous utilisons les identifiants trouvés pour nous connecter en SSH :

```bash
ssh Inorgaard@keeper.htb
```

<figure><img src="../../../.gitbook/assets/image (719).png" alt=""><figcaption></figcaption></figure>

### Flag user.txt :)

<figure><img src="../../../.gitbook/assets/image (720).png" alt="" width="563"><figcaption></figcaption></figure>

## Privilege Escalation

### **Dump de la base de données KeePass**

Nous trouvons un fichier ZIP `RT30000.zip` que nous téléchargeons sur notre machine :

```bash
python3 -m http.server 8080
```

```bash
wget http://10.10.11.227:8080/RT30000.zip
```

<figure><img src="../../../.gitbook/assets/image (721).png" alt=""><figcaption></figcaption></figure>

Après extraction, nous obtenons :

* **KeePassDumpFull.dmp**
* **passcodes.kdbx**

<figure><img src="../../../.gitbook/assets/image (723).png" alt=""><figcaption></figcaption></figure>

Nous tentons d'ouvrir `passcodes.kdbx` avec KeePassXC :

```bash
keepassxc passcodes.kdbx
```

Il demande un mot de passe. Nous tentons un bruteforce avec **John The Ripper**, sans succès.

<figure><img src="../../../.gitbook/assets/image (722).png" alt=""><figcaption></figcaption></figure>

### **Keepass - analyse du dump mémoire**

{% embed url="https://github.com/matro7sh/keepass-dump-masterkey" %}

Nous exploitons le fichier `.dmp` avec un script Python :

```bash
python3 poc.py KeePassDumpFull.dmp
```

Cela révèle des caractères non lisibles. Une recherche en ligne nous mène à un mot de passe probable :

<figure><img src="../../../.gitbook/assets/image (724).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (725).png" alt="" width="563"><figcaption></figcaption></figure>

**Résultat**: rødgrød med fløde

<figure><img src="../../../.gitbook/assets/image (726).png" alt="" width="563"><figcaption></figcaption></figure>

Nous utilisons ce mot de passe pour déverrouiller KeePass, ce qui nous donne une **clé chiffrée PuTTY et un mot de passe root**.

<figure><img src="../../../.gitbook/assets/image (727).png" alt=""><figcaption></figcaption></figure>

### Convertir la clé PuTTY en format OpenSSH

Nous devons convertir la clé PuTTY en format OpenSSH:

```bash
puttygen key.ppk -O private-openssh -o id_rsa
```

Ensuite, assurez-vous que votre clé privée a les bonnes permissions :

```bash
chmod 600 id_rsa
```

#### **Se connecter au serveur SSH**

```bash
ssh -i id_rsa root@10.10.11.227
```

<figure><img src="../../../.gitbook/assets/image (730).png" alt=""><figcaption></figcaption></figure>

### Flag root.txt :)

<figure><img src="../../../.gitbook/assets/image (731).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (732).png" alt="" width="417"><figcaption></figcaption></figure>
