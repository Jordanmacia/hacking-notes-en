---
description: >-
  Active Directory security notes for Active Directory Lab, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: flask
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

# Active Directory Lab

## Installation and configuration of the domain controller (DC)

#### 1. Installation de Windows Server

* Download **Windows Server 2022** ISO

{% embed url="https://www.microsoft.com/en-us/evalcenter/download-windows-server-2022" %}

* Select **Windows Server 2022 Standard (Evaluation)**

<figure><img src="../.gitbook/assets/{7E996479-527F-40BE-94D6-4840E71F0050}.png" alt=""><figcaption></figcaption></figure>

* Install the system on a virtual machine
* Installer **VMware Tools**

<figure><img src="../.gitbook/assets/{229AFF00-22A7-4EDB-BD03-AF43AA4A71CF}.png" alt=""><figcaption></figcaption></figure>

#### 2. Initial setup

* Edit **machine name**

<figure><img src="../.gitbook/assets/{062678A8-1C4A-46F0-8CAC-8AC7BFE4C47F}.png" alt=""><figcaption></figcaption></figure>

* Configurer une **adresse IP statique**

<figure><img src="../.gitbook/assets/{79E50A8D-5B11-4298-BD09-45BDD0E028B7}.png" alt=""><figcaption></figcaption></figure>

#### 3. Installing roles

* Install the role:
  * **Active Directory Domain Services (AD DS)**

<figure><img src="../.gitbook/assets/image (3172).png" alt=""><figcaption></figcaption></figure>

#### 4. Promotion to domain controller

* Create a **new forest**
* Domain name: `whoami.local`

<figure><img src="../.gitbook/assets/{0AC81069-5284-46B3-8312-27975D0D4FC8}.png" alt=""><figcaption></figcaption></figure>

* Restart the virtual machine after configuration

## Installing Windows 10 machines in the domain

{% embed url="https://software.download.prss.microsoft.com/dbazure/Win10_22H2_Spanish_x64v1.iso?t=8faab265-3c5c-460a-ae83-230703b31fd6&P1=1777739675&P2=601&P3=2&P4=ESZ9seUg91b93n2FgqYLYn08u1otAQpm6KUoqKs%2bPfI%2fRGyaR5gC6Z%2bpXtNfLTnRjZwTh0kYwqPjfq0n6jCpj9JH8gba3jIb3OHetCttHy4inx40XJRc7nvkHlJpxfz9q75MgH%2fJNsc3h9ONnCrJ16sUH9PmqmYXPYzSxRQ%2bVltoOyn%2bgWrRLvWlemNQ3BPk6GRx%2bMaFPHPxZcur%2bobP%2fa2%2bCe%2fnm4Ymh2fbIK4KS1e9mXZMCT4hNto6aLXUoAHE6mkoLtIJVAG0wXB%2bo3koJs%2f3Maq8OTxThJdmIAHaASjxSOdRRuqQzOzDiyjQBpmLtvodrW6VrbRBxNGZ9839Bg%3d%3d" %}

#### 1. Creation of machines

* Create two machines:
  * **WS01**
  * **WS02**

<figure><img src="../.gitbook/assets/{58592090-60B3-4E88-84F0-D7F9E05D7193}.png" alt=""><figcaption></figcaption></figure>

#### 2. Configuration des machines

* Modifier le nom des ordinateurs :
  * WS01
  * WS02

<figure><img src="../.gitbook/assets/{BEC0C63F-B6D3-4DB5-8579-27188741188E}.png" alt=""><figcaption></figcaption></figure>

Configure the IP address with DNS pointing to the domain controller:

* DNS : `172.16.0.100`

<figure><img src="../.gitbook/assets/image (3174).png" alt=""><figcaption></figcaption></figure>

* Change **advanced sharing** settings (network and discovery)

<figure><img src="../.gitbook/assets/image (3173).png" alt="" width="563"><figcaption></figcaption></figure>

#### 3. Creation of users

In the **Active Directory Administration Center**:

<figure><img src="../.gitbook/assets/{1BC3E755-F8B6-4F5C-B3C0-E907C950CE5E}.png" alt=""><figcaption></figcaption></figure>

Create two users:

* user1
* user2

<figure><img src="../.gitbook/assets/{60749964-2526-4990-98CC-3DB3265C3CF2}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/{691A4287-1B46-455E-8C48-FEF93032F378}.png" alt=""><figcaption></figcaption></figure>

#### 4. Domain Integration

* Go to: **Professional or educational access**

<figure><img src="../.gitbook/assets/image (3175).png" alt=""><figcaption></figcaption></figure>

* Choose: **Connect to a domain**
* Enter domain name: `whoami.local`
* Authenticate with a domain account

<figure><img src="../.gitbook/assets/{FAFBED6E-EDD1-450C-8CC8-505C27DE8A3A}.png" alt="" width="535"><figcaption></figcaption></figure>

## Active Directory Features: Users, Groups and OUs

In **Active Directory Users and Computers**, you can manage and modify the configuration of the forest and objects.

<figure><img src="../.gitbook/assets/image (3176).png" alt="" width="466"><figcaption></figcaption></figure>

#### User and OU management

<figure><img src="../.gitbook/assets/image (3177).png" alt="" width="418"><figcaption></figcaption></figure>

#### Example: creation of a department

<figure><img src="../.gitbook/assets/image (3178).png" alt=""><figcaption></figcaption></figure>

Create an **organizational unit (OU)**, for example:

* _Toulouse_
* Move existing users into this OU to organize the structure.

<figure><img src="../.gitbook/assets/{2CF10B62-6D8E-4945-9B34-438449D46821}.png" alt=""><figcaption></figcaption></figure>

#### Group management

*   Create groups, for example:

    * **IT**

    Add users to the group.

<figure><img src="../.gitbook/assets/image (3180).png" alt=""><figcaption></figcaption></figure>

A group can be **a member of another group**.

* Example:
  * The _IT_ group can be a member of the _Administrators_ group

The users then inherit the **permissions** of the parent group.

<figure><img src="../.gitbook/assets/image (3181).png" alt=""><figcaption></figcaption></figure>

#### Gestion des GPO (Group Policy Objects)

**GPO** allows you to manage configuration policies.

<figure><img src="../.gitbook/assets/{05C91C61-EC64-40CB-A870-8453181CA0CF}.png" alt=""><figcaption></figcaption></figure>

#### Creating a GPO

* Go to: **Group Policy Management**

<figure><img src="../.gitbook/assets/{501F9469-78FB-4BF6-867F-5597B5C99ACE}.png" alt="" width="475"><figcaption></figcaption></figure>

* Click the OU, for example **Toulouse**
* Create a new **GPO**

<figure><img src="../.gitbook/assets/image (3182).png" alt=""><figcaption></figcaption></figure>

* Edit the policy

<figure><img src="../.gitbook/assets/image (3184).png" alt=""><figcaption></figcaption></figure>

#### Types of policies

GPOs can be applied according to:

* **User**
* **Ordinateur**

<figure><img src="../.gitbook/assets/{D1E2524F-382F-46EF-844F-3C6A4AB87EBC}.png" alt=""><figcaption></figcaption></figure>

#### Example: run a script at session start

* Go to:\
  **User Configuration → Windows Settings → Scripts (Logon)**
* Create a `script.bat` file with the contents

{% code overflow="wrap" %}
```bash
calc.exe
```
{% endcode %}

<figure><img src="../.gitbook/assets/image (3185).png" alt=""><figcaption></figcaption></figure>

Result: the calculator opens when the user logs in.

<figure><img src="../.gitbook/assets/{1A27CE21-BAB8-44C7-8EFD-773AFDF3D83A}.png" alt=""><figcaption></figcaption></figure>

#### Shared Resources (SMB)

Creating a share

* Go to:\
  **Server Manager → File and Storage Services → Shares**

<figure><img src="../.gitbook/assets/image (3186).png" alt=""><figcaption></figcaption></figure>

* Create a new SMB share, for example:
  * Dossier local : `C:\Shares\it`
  * Network path: `\\DC01\it`

<figure><img src="../.gitbook/assets/image (3187).png" alt=""><figcaption></figcaption></figure>

#### Automatic mounting via GPO

To automatically connect the share:

<figure><img src="../.gitbook/assets/image (3188).png" alt=""><figcaption></figcaption></figure>

* Utiliser un script :

{% code overflow="wrap" %}
```bash
net use t: \\172.16.0.100\it
```
{% endcode %}

<figure><img src="../.gitbook/assets/image (3189).png" alt=""><figcaption></figcaption></figure>

Result: the network drive automatically appears on the workstations.

<figure><img src="../.gitbook/assets/image (3191).png" alt=""><figcaption></figcaption></figure>

#### Point of vigilance (security)

Pay attention to these folders:

* **NETLOGON**
* **SYSVOL**

<figure><img src="../.gitbook/assets/image (3190).png" alt=""><figcaption></figcaption></figure>
