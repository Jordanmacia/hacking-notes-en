---
icon: microsoft
---

# Laboratoire

## Installation et configuration du contrôleur de domaine (DC)

#### 1. Installation de Windows Server

* Télécharger l’ISO de **Windows Server 2022**

{% embed url="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2022" %}

* Sélectionner **Windows Server 2022 Standard (Evaluation)**

<figure><img src="../.gitbook/assets/{7E996479-527F-40BE-94D6-4840E71F0050}.png" alt=""><figcaption></figcaption></figure>

* Installer le système sur une machine virtuelle
* Installer **VMware Tools**

<figure><img src="../.gitbook/assets/{229AFF00-22A7-4EDB-BD03-AF43AA4A71CF}.png" alt=""><figcaption></figcaption></figure>

#### 2. Configuration initiale

* Modifier le **nom de la machine**

<figure><img src="../.gitbook/assets/{062678A8-1C4A-46F0-8CAC-8AC7BFE4C47F}.png" alt=""><figcaption></figcaption></figure>

* Configurer une **adresse IP statique**

<figure><img src="../.gitbook/assets/{79E50A8D-5B11-4298-BD09-45BDD0E028B7}.png" alt=""><figcaption></figcaption></figure>

#### 3. Installation des rôles

* Installer le rôle :
  * **Services de domaine Active Directory (AD DS)**

<figure><img src="../.gitbook/assets/image (3172).png" alt=""><figcaption></figcaption></figure>

#### 4. Promotion en contrôleur de domaine

* Créer une **nouvelle forêt**
* Nom de domaine : `whoami.local`

<figure><img src="../.gitbook/assets/{0AC81069-5284-46B3-8312-27975D0D4FC8}.png" alt=""><figcaption></figcaption></figure>

* Redémarrer la machine virtuelle après configuration

## Installation des machines Windows 10 dans le domaine

{% embed url="https://software.download.prss.microsoft.com/dbazure/Win10_22H2_Spanish_x64v1.iso?t=8faab265-3c5c-460a-ae83-230703b31fd6&P1=1777739675&P2=601&P3=2&P4=ESZ9seUg91b93n2FgqYLYn08u1otAQpm6KUoqKs%2bPfI%2fRGyaR5gC6Z%2bpXtNfLTnRjZwTh0kYwqPjfq0n6jCpj9JH8gba3jIb3OHetCttHy4inx40XJRc7nvkHlJpxfz9q75MgH%2fJNsc3h9ONnCrJ16sUH9PmqmYXPYzSxRQ%2bVltoOyn%2bgWrRLvWlemNQ3BPk6GRx%2bMaFPHPxZcur%2bobP%2fa2%2bCe%2fnm4Ymh2fbIK4KS1e9mXZMCT4hNto6aLXUoAHE6mkoLtIJVAG0wXB%2bo3koJs%2f3Maq8OTxThJdmIAHaASjxSOdRRuqQzOzDiyjQBpmLtvodrW6VrbRBxNGZ9839Bg%3d%3d" %}

#### 1. Création des machines

* Créer deux machines :
  * **WS01**
  * **WS02**

<figure><img src="../.gitbook/assets/{58592090-60B3-4E88-84F0-D7F9E05D7193}.png" alt=""><figcaption></figcaption></figure>

#### 2. Configuration des machines

* Modifier le nom des ordinateurs :
  * WS01
  * WS02

<figure><img src="../.gitbook/assets/{BEC0C63F-B6D3-4DB5-8579-27188741188E}.png" alt=""><figcaption></figcaption></figure>

Configurer l’adresse IP avec le DNS pointant vers le contrôleur de domaine :

* DNS : `172.16.0.100`

<figure><img src="../.gitbook/assets/image (3174).png" alt=""><figcaption></figcaption></figure>

* Modifier les paramètres de **partage avancé** (réseau et découverte)

<figure><img src="../.gitbook/assets/image (3173).png" alt="" width="563"><figcaption></figcaption></figure>

#### 3. Création des utilisateurs

Dans le **Centre d’administration Active Directory** :

<figure><img src="../.gitbook/assets/{1BC3E755-F8B6-4F5C-B3C0-E907C950CE5E}.png" alt=""><figcaption></figcaption></figure>

Créer deux utilisateurs :

* user1
* user2

<figure><img src="../.gitbook/assets/{60749964-2526-4990-98CC-3DB3265C3CF2}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/{691A4287-1B46-455E-8C48-FEF93032F378}.png" alt=""><figcaption></figcaption></figure>

#### 4. Intégration au domaine

* Aller dans : **Accès professionnel ou scolaire**

<figure><img src="../.gitbook/assets/image (3175).png" alt=""><figcaption></figcaption></figure>

* Choisir : **Se connecter à un domaine**
* Entrer le nom de domaine : `whoami.local`
* S’authentifier avec un compte du domaine

<figure><img src="../.gitbook/assets/{FAFBED6E-EDD1-450C-8CC8-505C27DE8A3A}.png" alt="" width="535"><figcaption></figcaption></figure>

## Caractéristiques d’Active Directory : Utilisateurs, Groupes et OU

Dans **Utilisateurs et ordinateurs Active Directory**, on peut gérer et modifier la configuration de la forêt et des objets.

<figure><img src="../.gitbook/assets/image (3176).png" alt="" width="466"><figcaption></figcaption></figure>

#### Gestion des utilisateurs et des OU

<figure><img src="../.gitbook/assets/image (3177).png" alt="" width="418"><figcaption></figcaption></figure>

#### Exemple : création d’un département

<figure><img src="../.gitbook/assets/image (3178).png" alt=""><figcaption></figcaption></figure>

Créer une **unité organisationnelle (OU)**, par exemple :

* _Toulouse_
* Déplacer les utilisateurs existants dans cette OU pour organiser la structure.

<figure><img src="../.gitbook/assets/{2CF10B62-6D8E-4945-9B34-438449D46821}.png" alt=""><figcaption></figcaption></figure>

#### Gestion des groupes

*   Créer des groupes, par exemple :

    * **IT**

    Ajouter des utilisateurs au groupe.

<figure><img src="../.gitbook/assets/image (3180).png" alt=""><figcaption></figcaption></figure>

Un groupe peut être **membre d’un autre groupe**.

* Exemple :
  * Le groupe _IT_ peut être membre du groupe _Administrateurs_

Les utilisateurs héritent alors des **permissions** du groupe parent.

<figure><img src="../.gitbook/assets/image (3181).png" alt=""><figcaption></figcaption></figure>

#### Gestion des GPO (Group Policy Objects)

Les **GPO** permettent de gérer les politiques de configuration.

<figure><img src="../.gitbook/assets/{05C91C61-EC64-40CB-A870-8453181CA0CF}.png" alt=""><figcaption></figcaption></figure>

#### Création d’une GPO

* Aller dans : **Gestion des stratégies de groupe**

<figure><img src="../.gitbook/assets/{501F9469-78FB-4BF6-867F-5597B5C99ACE}.png" alt="" width="475"><figcaption></figcaption></figure>

* Cliquer sur l’OU (ex : Toulouse)
* Créer une nouvelle **GPO**

<figure><img src="../.gitbook/assets/image (3182).png" alt=""><figcaption></figcaption></figure>

* Modifier la politique

<figure><img src="../.gitbook/assets/image (3184).png" alt=""><figcaption></figcaption></figure>

#### Types de politiques

Les GPO peuvent être appliquées selon :

* **Utilisateur**
* **Ordinateur**

<figure><img src="../.gitbook/assets/{D1E2524F-382F-46EF-844F-3C6A4AB87EBC}.png" alt=""><figcaption></figcaption></figure>

#### Exemple : exécuter un script au démarrage de session

* Aller dans :\
  **Configuration utilisateur → Paramètres Windows → Scripts (Ouverture de session)**
* Créer un fichier `script.bat` avec le contenu

{% code overflow="wrap" %}
```bash
calc.exe
```
{% endcode %}

<figure><img src="../.gitbook/assets/image (3185).png" alt=""><figcaption></figcaption></figure>

Résultat : la calculatrice s’ouvre à la connexion de l’utilisateur.

<figure><img src="../.gitbook/assets/{1A27CE21-BAB8-44C7-8EFD-773AFDF3D83A}.png" alt=""><figcaption></figcaption></figure>

#### Ressources partagées (SMB)

Création d’un partage

* Aller dans :\
  **Gestionnaire de serveur → Services de fichiers et de stockage → Partages**

<figure><img src="../.gitbook/assets/image (3186).png" alt=""><figcaption></figcaption></figure>

* Créer un nouveau partage SMB, par exemple :
  * Dossier local : `C:\Shares\it`
  * Chemin réseau : `\\DC01\it`

<figure><img src="../.gitbook/assets/image (3187).png" alt=""><figcaption></figcaption></figure>

#### Montage automatique via GPO

Pour connecter automatiquement le partage :

<figure><img src="../.gitbook/assets/image (3188).png" alt=""><figcaption></figcaption></figure>

* Utiliser un script :

{% code overflow="wrap" %}
```bash
net use t: \\172.16.0.100\it
```
{% endcode %}

<figure><img src="../.gitbook/assets/image (3189).png" alt=""><figcaption></figcaption></figure>

Résultat : le lecteur réseau apparaît automatiquement sur les postes.

<figure><img src="../.gitbook/assets/image (3191).png" alt=""><figcaption></figcaption></figure>

#### Point de vigilance (sécurité)

Attention aux dossiers :

* **NETLOGON**
* **SYSVOL**

<figure><img src="../.gitbook/assets/image (3190).png" alt=""><figcaption></figcaption></figure>
