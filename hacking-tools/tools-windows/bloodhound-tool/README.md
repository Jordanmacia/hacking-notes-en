---
icon: diagram-project
---

# BloodHound - Outil

> **BloodHound** est un outil de cartographie des relations Active Directory, utilisé pour identifier des chemins d'attaque potentiels dans un domaine. Il analyse les permissions, groupes, et relations entre utilisateurs, machines, et objets pour aider à escalader les privilèges ou obtenir un accès stratégique.

<details>

<summary>Installation Bloodhound:</summary>

```bash
apt install neo4j bloodhound
neo4j console &> /dev/null & disown
lsof -i:7474
```

**Connexion à Bloodhound avec les identifiants neo4j:neo4j.**

![](https://hacking-notes-jordan.gitbook.io/~gitbook/image?url=https:%2F%2F3892280740-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FOeqybfPyWliD6m1hbKa3%252Fuploads%252F5FZcDczkNZW0GsV9GveF%252Fimage.png%3Falt=media%26token=5de0c395-08b3-4abc-b373-683dddae7528\&width=300\&dpr=4\&quality=100\&sign=24bf837c04919e72ec25399b5eb63e0e4c1ea9abe1362606119b2c5ac4d8fd74)

**Lancement de Bloodhound.**

```bash
bloodhound &> /dev/null & disown
```

<img src="../../../.gitbook/assets/image (1577).png" alt="" data-size="original">

</details>

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="sharphound.ps1.md">sharphound.ps1.md</a></td></tr><tr><td><a href="bloodhund-python.md">bloodhund-python.md</a></td></tr></tbody></table>

<figure><img src="../../../.gitbook/assets/image (2801).png" alt=""><figcaption></figcaption></figure>
