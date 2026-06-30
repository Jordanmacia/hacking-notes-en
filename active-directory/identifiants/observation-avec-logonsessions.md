---
icon: key
---

# Observation des sessions avec LogonSessions

Depuis une PowerShell lancée sur la machine, on peut exécuter :

```bash
.\logonsession64.exe
```

Dans le lab, on peut observer que certaines informations liées à des utilisateurs du domaine sont présentes en mémoire, par exemple sous forme de session :

```bash
Cached Interactive
```

Cela indique qu’un utilisateur s’est déjà authentifié sur la machine et que Windows conserve certaines informations nécessaires au fonctionnement de la session.

<figure><img src="../../.gitbook/assets/{1E889706-DAAC-468A-997A-15DAC5F80399}.png" alt=""><figcaption></figcaption></figure>
