---
icon: key
---

# Observation des sessions de connexion

#### Outil LogonSessions

Pour voir les sessions de connexion présentes sur la machine, on utilise l’outil :

```bash
.\logonsessions.exe
```

Cet outil permet d’observer les différentes sessions actives sur le système.

On peut voir, par exemple :

* une session utilisateur standard ;
* une session administrateur ;
* une session réseau ;
* une session de service.

<figure><img src="../../.gitbook/assets/image (3290).png" alt=""><figcaption></figcaption></figure>

#### Afficher les processus associés

Pour afficher les processus liés aux logon sessions :

```bash
.\logonsessions.exe -p
```

L’option `-p` permet d’associer les processus aux sessions de connexion.

Cela permet de comprendre quels processus utilisent quel contexte de sécurité.

<figure><img src="../../.gitbook/assets/image (3291).png" alt=""><figcaption></figcaption></figure>

#### Exemple d’observation

Dans le lab, lorsqu’un administrateur du domaine se connecte à un partage distant :

```bash
cd \\WS01\c$
```

<figure><img src="../../.gitbook/assets/image (3293).png" alt=""><figcaption></figcaption></figure>

On peut observer une session de type :

```bash
Logon Type : Network
Authentication Package : Kerberos
```

Cela indique que l’accès réseau a été réalisé via Kerberos.

<figure><img src="../../.gitbook/assets/image (3294).png" alt=""><figcaption></figcaption></figure>
