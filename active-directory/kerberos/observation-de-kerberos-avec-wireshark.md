---
icon: ticket
---

# Observation de Kerberos avec Wireshark

### Observation d’une authentification

On ouvre Wireshark, puis on se connecte avec un utilisateur, par exemple :

```
user1
```

Dans Wireshark, on peut filtrer le trafic Kerberos avec :

```
kerberos
```

On observe alors les échanges :

```bash
AS-REQ
AS-REP
TGS-REQ
TGS-REP
```

<figure><img src="../../.gitbook/assets/{BB1E1E17-1E72-4CFA-9A55-5C93C28496AC}.png" alt=""><figcaption></figcaption></figure>

### Exemple avec accès à un partage sans permissions

Depuis `user2`, on tente d’accéder à un partage administratif :

```
cd \\WS01\C$
```

Dans Wireshark, on peut observer :

```
TGS-REQ
TGS-REP
SMB Access Denied
```

<figure><img src="../../.gitbook/assets/{BEAA2E5F-3867-4FF0-8690-E2E5E50AF4F8}.png" alt=""><figcaption></figcaption></figure>

Cela signifie que :

1. l’utilisateur demande un ticket de service ;
2. le KDC délivre le ticket ;
3. le ticket est présenté au serveur ;
4. le serveur refuse l’accès à cause des permissions SMB ou NTFS.

### Ticket et authenticator

Lors de l’accès à un service, le client envoie généralement :

* un ticket de service ;
* un authenticator.

Le ticket prouve que le KDC a autorisé l’accès au service.

L’authenticator permet de prouver que le client est bien celui qui utilise le ticket.

<figure><img src="../../.gitbook/assets/{1F228000-B616-47CB-B34B-20A5DB584B21}.png" alt=""><figcaption></figcaption></figure>
