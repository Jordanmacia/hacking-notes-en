---
icon: key
---

# Observation des tokens avec Process Explorer

#### Lancer Process Explorer

On lance Process Explorer dans une session PowerShell administrateur :

```powershell
.\procexp64.exe
```

Ensuite, on ouvre aussi un `cmd` sans droits administrateur.

Cela permet de comparer :

* un processus élevé ;
* un processus non élevé ;
* les tokens associés ;
* les privilèges disponibles.

<figure><img src="../../.gitbook/assets/image (3295).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (3296).png" alt=""><figcaption></figcaption></figure>

#### Vérifier le token d’un processus

Dans Process Explorer :

```bash
Processus → Propriétés → Security
```

Dans cet onglet, on peut voir :

* l’utilisateur associé au processus ;
* les groupes ;
* les privilèges ;
* le niveau d’intégrité ;
* la logon session.

#### Exemple dans le lab

Exemples de logon sessions observées :

```bash
Administrateur : Logon session 9d72b1
user1          : Logon session 955ec3
```

Cela montre que chaque session possède son propre contexte de sécurité.

<figure><img src="../../.gitbook/assets/image (3297).png" alt=""><figcaption></figcaption></figure>
