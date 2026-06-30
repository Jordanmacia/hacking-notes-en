---
icon: key
---

# Extraction de LSASS et de SAM sous Windows

### Exécution dans le lab

Dans le lab, on ouvre plusieurs sessions PowerShell :

* deux sessions avec un administrateur local ;
* une session avec un administrateur du domaine.

<figure><img src="../../.gitbook/assets/{F97C5D39-C7C3-4FB7-9D35-91D6C6B0DF0B}.png" alt=""><figcaption></figcaption></figure>

Ensuite, on lance l’outil depuis une PowerShell administrateur locale :

```bash
.\mimikats.exe
```

<figure><img src="../../.gitbook/assets/{5FA0A2F7-2F2D-4D33-88A3-3A77A6B505B3}.png" alt=""><figcaption></figcaption></figure>

### Afficher les informations des sessions

Dans l’outil :

```powershell
sekurlsa::logonpasswords
```

Cette commande affiche les informations liées aux sessions d’authentification présentes en mémoire.

Selon le contexte, on peut y voir des informations comme :

* utilisateurs connectés ;
* domaine ;
* type d’authentification ;
* hashes ;
* tickets ou éléments liés à Kerberos ;
* sessions interactives ou réseau.

<figure><img src="../../.gitbook/assets/image (3298).png" alt=""><figcaption></figcaption></figure>

### Crack d’un hash NTLM

Si un hash NTLM est récupéré dans le lab, il peut être testé avec John :

```bash
john --format=NT admin.hash
```

Cela permet d’illustrer le risque des mots de passe faibles ou réutilisés.

<figure><img src="../../.gitbook/assets/{5281B1A9-6539-479E-B32F-E7940E736221}.png" alt=""><figcaption></figcaption></figure>
