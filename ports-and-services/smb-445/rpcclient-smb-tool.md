---
icon: network-wired
---

# RPCClient (outil SMB)

> Un **RPCClient** est un programme permettant d'effectuer des appels de procédure à distance. Il permet à un client d'exécuter des fonctions ou des méthodes sur un serveur distant, comme si elles étaient exécutées localement. Le client envoie une requête au serveur via un réseau, et le serveur exécute la fonction demandée et renvoie le résultat au client. Cette communication est couramment utilisée dans les architectures distribuées pour faciliter l'interaction entre différents systèmes.

### **Connexion au Contrôleur de Domaine:**

**1. Connexion initiale sans authentification**\
Commande pour se connecter au contrôleur de domaine sans fournir de mot de passe (utilisation de l'option `-N` pour ne pas envoyer de mot de passe) :

```bash
rpcclient -U "" 10.10.10.175 -N
```

**2. Énumération des utilisateurs du domaine**\
Pour lister les utilisateurs du domaine:

```bash
enumdomusers
```

<figure><img src="../../.gitbook/assets/image (1567).png" alt=""><figcaption></figcaption></figure>

**3. Liste des groupes du domaine**\
Commande pour lister les groupes du domaine :

```bash
rpcclient -U "" 10.10.10.161 -N -c 'enumdomgroups'
```

<figure><img src="../../.gitbook/assets/image (1569).png" alt=""><figcaption></figcaption></figure>

### **Exploration des utilisateurs et groupes**

**1. Connexion avec un mot de passe**\
Connexion au contrôleur de domaine avec un mot de passe spécifique :

```bash
rpcclient -U "<password>" 10.10.10.10
```

<figure><img src="../../.gitbook/assets/image (2095).png" alt=""><figcaption></figcaption></figure>

**2. Identifier les membres du groupe administrateur**\
Pour identifier les membres du groupe administrateur (identifiant `0x200`) :

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'querygroupmem 0x200'
```

**3. Obtenir les utilisateurs dans un groupe spécifique**\
Pour obtenir les utilisateurs dans un groupe particulier (identifiant `0x1f4`) :

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'queryuser 0x1f4'
```

<figure><img src="../../.gitbook/assets/image (2096).png" alt=""><figcaption></figcaption></figure>

**4. Énumérer les descriptions des utilisateurs**\
Pour énumérer les descriptions de tous les utilisateurs :

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'querydispinfo'
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/image (2097).png" alt=""><figcaption></figcaption></figure></div>

### Énumération du domaine:

**1. Connexion au domaine avec des informations d'authentification**\
Connexion au contrôleur de domaine avec des informations d'authentification :

```bash
rpcclient -U 'ldap%nvEfEK16^1aM4$e7AclUf8x$tRWxPWO1%lmz' 10.10.11.174
```

**2. Liste des utilisateurs du domaine**

Pour lister les utilisateur du domaine

```
enumdomusers
```

<figure><img src="../../.gitbook/assets/image (1541).png" alt=""><figcaption></figcaption></figure>

**3. Liste des groupes du domaine**\
Pour lister les groupes du domaine :

```bash
enumdomgroups
```

<figure><img src="../../.gitbook/assets/image (1543).png" alt=""><figcaption></figcaption></figure>

**4. Description des utilisateurs**\
Pour obtenir la description des utilisateurs :

```bash
querydispinfo
```

<figure><img src="../../.gitbook/assets/image (1544).png" alt=""><figcaption></figcaption></figure>

**5. Insertion des utilisateurs valides dans un fichier**\
Pour insérer tous les utilisateurs valides dans un fichier :

```bash
rpcclient -U 'ldap%nvEfEK16^1aM4$e7AclUf8x$tRWxPWO1%lmz' 10.10.11.174 -c 'enumdomusers' | grep -oP '\[.*?\]' | grep -v 0x |tr -d '[]'
```

<figure><img src="../../.gitbook/assets/image (1545).png" alt=""><figcaption></figcaption></figure>
