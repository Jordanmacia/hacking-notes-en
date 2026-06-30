---
description: >-
  Greenhorn HackTheBox Easy Linux machine writeup covering Discovering embedded passwords in Git repositories, Unhashed SHA-512 passwords, Pluck exploitation, and Decrypting pixelated passwords (using DEPIX), with practical commands, foothold analysis, and privilege escalation notes.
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
# Greenhorn HackTheBox Writeup
{% embed url="https://app.hackthebox.com/machines/GreenHorn" %}

{% hint style="warning" %}
**Skills:**

* Discovering embedded passwords in Git repositories
* Unhashed SHA-512 passwords
* Pluck Explotation
* Decrypting pixelated passwords (using DEPIX)
{% endhint %}

## Reconnaissance: <a href="#reconnaissance" id="reconnaissance"></a>

**Création de l'espace de travail :**

Nous établirons notre espace de travail en créant trois dossiers pour stocker les contenus importants, les exploits et les résultats de la reconnaissance à l'aide de Nmap.

<figure><img src="../../../.gitbook/assets/image (1433).png" alt="" width="563"><figcaption></figcaption></figure>

**Vérification de la Connectivité VPN**

Vérification de la connexion VPN pour assurer une communication stable avec la machine cible.

<figure><img src="../../../.gitbook/assets/image (1434).png" alt="" width="563"><figcaption></figcaption></figure>

**Recherche des ports ouverts avec Nmap :**

Exploration des ports ouverts et exportation dans le fichier "allPorts" dans le répertoire Nmap:

```bash
nmap -p- --open -sS --min-rate 5000 -vvv -n -Pn 10.10.11.25 -oG allPorts
```

<figure><img src="../../../.gitbook/assets/image (1435).png" alt=""><figcaption></figcaption></figure>

**Analyse des ports ouverts avec extractPorts:**

Utilisation de la fonction extractPorts pour afficher de manière synthétique les ports ouverts et les copier dans le clipboard (22,80,3000)

<figure><img src="../../../.gitbook/assets/image (1436).png" alt="" width="563"><figcaption></figcaption></figure>

**Scan de la version des ports avec Nmap:**

Utilisation de Nmap pour scanner la version des ports et extraction des informations dans le fichier "targeted" :

```bash
nmap -sCV -p80,22,3000 10.10.11.25 -oN targeted
```

<figure><img src="../../../.gitbook/assets/image (1437).png" alt=""><figcaption></figcaption></figure>

Pour résoudre les noms de domaine en adresses IP via DNS, on insère dans le fichier `/etc/hosts` le nom de domaine associé à son adresse IP

<figure><img src="../../../.gitbook/assets/image (1438).png" alt="" width="563"><figcaption></figcaption></figure>

### **Découverte de mots de passe :**

Sur le port 3000, nous trouvons un service exposé de type Git, similaire à GitHub, mais destiné à un usage interne en entreprise

<figure><img src="../../../.gitbook/assets/image (1440).png" alt=""><figcaption></figcaption></figure>

Nous procédons à la création d'un compte

<figure><img src="../../../.gitbook/assets/image (1427).png" alt=""><figcaption></figcaption></figure>

Parmi les fichiers du projet, nous trouvons un fichier contenant un mot de passe dans "`pass.php`" :

<figure><img src="../../../.gitbook/assets/image (1425).png" alt=""><figcaption></figcaption></figure>

```
d5443aef1b64544f3685bf112f6c405218c573c7279a831b1fe9612e3a4d770486743c5580556c0d838b51749de15530f87fb793afdcc689b6b39024d7790163
```

<figure><img src="../../../.gitbook/assets/image (1424).png" alt=""><figcaption></figcaption></figure>

Ce hash est en SHA512. Après décryptage, nous obtenons le mot de passe **`iloveyou1`**.

{% embed url="https://10015.io/tools/sha512-encrypt-decrypt" %}

<figure><img src="../../../.gitbook/assets/image (1432).png" alt=""><figcaption></figcaption></figure>

## Vulnerability Pluck (cms): <a href="#vulnerabilite-chamilo-gestionnaire-de-contenu" id="vulnerabilite-chamilo-gestionnaire-de-contenu"></a>

Sur le port 80, nous trouvons un service web Pluck.

<figure><img src="../../../.gitbook/assets/image (1439).png" alt=""><figcaption></figcaption></figure>

Le fichier `login.php` demande un mot de passe pour accéder à l'interface du gestionnaire.

<figure><img src="../../../.gitbook/assets/image (1422).png" alt=""><figcaption></figcaption></figure>

Le gestionnaire de contenue a une version `4.7.18`, vulnérable à une exécution de code à distance (RCE).

<figure><img src="../../../.gitbook/assets/image (1423).png" alt=""><figcaption></figcaption></figure>

{% embed url="https://github.com/Rai2en/CVE-2023-50564_Pluck-v4.7.18_PoC" %}

### Fase d'exploitation:

1. Cloner le dépôt contenant le script d'exploit :

```bash
git clone https://github.com/Rai2en/CVE-2023-50564_Pluck-v4.7.18_PoC.git
cd CVE-2023-50564_Pluck-v4.7.18_PoC
```

2. Nous modifions le script `poc.py` avec l'adresse IP du serveur et le mot de passe "_iloveyou1_".

<figure><img src="../../../.gitbook/assets/image (2254).png" alt=""><figcaption></figcaption></figure>

2. Ensuite, nous créons un fichier `payload.zip` contenant [`shell.php`](https://raw.githubusercontent.com/pentestmonkey/php-reverse-shell/refs/heads/master/php-reverse-shell.php), avec les champs \<your\_ip> et ajustés pour correspondre à notre IP et au port d'écoute.

<figure><img src="../../../.gitbook/assets/image (1429).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (1430).png" alt="" width="512"><figcaption></figcaption></figure>

5. Nous exécutons le script d'exploitation :

```bash
python poc.py

/home/jordan/......./payload.zip
```

<figure><img src="../../../.gitbook/assets/image (1420).png" alt=""><figcaption></figcaption></figure>

En parallèle, nous ouvrons une session d'écoute sur le port `4444` avec Netcat et obtenons l'accès au serveur en tant qu'utilisateur `www-data`.

<figure><img src="../../../.gitbook/assets/image (1421).png" alt=""><figcaption></figcaption></figure>

En inspectant le fichier `/etc/passwd`, nous découvrons l'utilisateur "junior". Nous réussissons à nous connecter avec le mot de passe **iloveyou1** :

<figure><img src="../../../.gitbook/assets/image (1419).png" alt=""><figcaption></figcaption></figure>

### Obtention flag user.txt:

<figure><img src="../../../.gitbook/assets/image (2255).png" alt="" width="563"><figcaption></figcaption></figure>

## Privilege Escalation: <a href="#elevation-de-privileges" id="elevation-de-privileges"></a>

1. Nous localisons le fichier PDF : `Using OpenVAS.pdf`.
2. Transfer le fichier à l'aide de Python 3 en exécutant:

```bash
python3 -m http.server 1234
```

<figure><img src="../../../.gitbook/assets/image (2256).png" alt="" width="563"><figcaption></figcaption></figure>

3. Nous téléchargeons le fichier PDF avec la commande suivante :

<pre class="language-bash"><code class="lang-bash"><strong>wget http://10.10.11.25:1234/Using%20OpenVAS.pdf
</strong></code></pre>

<figure><img src="../../../.gitbook/assets/image (2257).png" alt=""><figcaption></figcaption></figure>

À l'ouverture de ce fichier, nous découvrons le mot de passe pixelisé pour le compte administrateur

<figure><img src="../../../.gitbook/assets/image (2258).png" alt=""><figcaption></figcaption></figure>

### Décryptage du mot de passe :

Pour déchiffrer le mot de passe masqué, nous utilisons le logiciel Depix :

{% embed url="https://github.com/spipm/Depix" %}

<figure><img src="../../../.gitbook/assets/image (2261).png" alt=""><figcaption></figcaption></figure>

```bash
git clone https://github.com/spipm/Depix
cd Depix
```

Ensuite, nous exécutons la commande :

```bash
python3 depix.py \
    -p pixel.png \
    -s images/searchimages/debruinseq_notepad_Windows10_closeAndSpaced.png \
    -o /home/jordan/Desktop/password.png
```

<figure><img src="../../../.gitbook/assets/image (2260).png" alt=""><figcaption></figcaption></figure>

Le mot de passe déchiffré est :

<figure><img src="../../../.gitbook/assets/image (2265).png" alt=""><figcaption></figcaption></figure>

`sidefromsidetheothersidesidefromsidetheotherside`

Nous nous connectons en tant qu'utilisateur root avec ce mot de passe.

<figure><img src="../../../.gitbook/assets/image (2262).png" alt="" width="554"><figcaption></figcaption></figure>

### Flag root :)

<figure><img src="../../../.gitbook/assets/image (2263).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (1418).png" alt="" width="563"><figcaption></figcaption></figure>
