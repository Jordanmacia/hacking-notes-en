---
icon: ticket
---

# Composants clés de Kerberos

#### KDC

Le **KDC**, ou **Key Distribution Center**, est installé sur le contrôleur de domaine.

Il est responsable de l’émission des tickets Kerberos.

Il contient deux composants principaux :

* **AS** : Authentication Service ;
* **TGS** : Ticket Granting Service.

#### AS — Authentication Service

L’**AS** est la partie du KDC chargée de l’authentification initiale de l’utilisateur.

Il intervient lorsque l’utilisateur se connecte au domaine.

#### TGS — Ticket Granting Service

Le **TGS** est la partie du KDC chargée de fournir des tickets pour accéder à des services spécifiques.

Exemples de services :

* partage SMB ;
* service HTTP ;
* MSSQL ;
* LDAP ;
* CIFS ;
* service applicatif interne.

#### Compte krbtgt

Dans Active Directory, un compte spécial est créé par défaut :

```
krbtgt
```

Ce compte est utilisé par le KDC pour signer et chiffrer certains tickets Kerberos.

Il est extrêmement sensible, car il est lié au fonctionnement de l’authentification Kerberos dans le domaine.

<figure><img src="../../.gitbook/assets/{7BBF6600-3664-4149-8F1E-EEF1CFBBD6E6}.png" alt=""><figcaption></figcaption></figure>
