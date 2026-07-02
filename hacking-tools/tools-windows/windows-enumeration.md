---
icon: windows
---

# Énumération Windows

### Metasploit Windows Enumeration

Pour trouver des exploits d'escalade de privilèges basés sur des vulnérabilités du noyau, nous pouvons utiliser **multi/recon/local/_exploit/_suggester** dans Metasploit, un module qui analyse la version du noyau pour identifier des exploits potentiels.

```bash
use multi/recon/local_exploit_suggester 
```

<figure><img src="../../.gitbook/assets/image (605).png" alt=""><figcaption></figcaption></figure>

### Manual Windows Enumeration

{% embed url="https://github.com/gr33nm0nk2802/Windows-Exploit-Suggester" %}

Commencer par lister les informations système avec la commande `systeminfo` :

```bash
systeminfo
```

* Copier tout le résultat dans un fichier appelé **win.txt**.

<figure><img src="../../.gitbook/assets/image (606).png" alt=""><figcaption></figcaption></figure>

Utiliser le script **windows-exploit-suggester** pour trouver des exploits correspondant à la version du système :

```bash
./windows-exploit-suggester.py --update 
```

```bash
./windows-exploit-suggester.py --database 2025-03-29-mssb.xls  --systeminfo win.txt 
```

<figure><img src="../../.gitbook/assets/image (607).png" alt=""><figcaption></figcaption></figure>

* Cela générera une liste d'exploits potentiels pour la machine cible.

### PowerShell Script Enumeration

> JAWS est un script PowerShell conçu pour aider les testeurs d'intrusion (et les participants aux CTF) à identifier rapidement les vecteurs d'escalade de privilèges potentiels sur les systèmes Windows. Il est écrit en PowerShell 2.0 et devrait donc fonctionner sur toutes les versions de Windows depuis Windows 7.

{% embed url="https://github.com/411Hall/JAWS" %}

Commande :

{% code overflow="wrap" %}
```
CMD C:/temp> powershell.exe -ExecutionPolicy Bypass -File ./jaws-enum.ps1 -OutputFilename JAWS-Enum.txt
```
{% endcode %}
