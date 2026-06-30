---
icon: ticket
---

# TGS-REP Roasting ou Kerberoasting

### Principe

Le **Kerberoasting** consiste à demander des tickets de service Kerberos pour des comptes ayant un **SPN**, puis à tenter de casser hors ligne la partie chiffrée du ticket.

Un **SPN**, ou **Service Principal Name**, associe un service à un compte Active Directory.

Exemples de SPN :

{% code overflow="wrap" %}
```bash
HTTP/webserver.whoami.local
MSSQLSvc/sql01.whoami.local
CIFS/ws01.whoami.local
MailSrv/MS01.corp.local
```
{% endcode %}

### Objectif

L’objectif du Kerberoasting est de cibler des comptes de service.

Si le mot de passe du compte de service est faible, le ticket récupéré peut être cracké hors ligne.

### Vérifier les SPN d’un ordinateur

Avec PowerView :

{% code overflow="wrap" %}
```bash
Get-NetComputer -Identity WS01
```
{% endcode %}

On peut voir des SPN par défaut comme :

{% code overflow="wrap" %}
```powershell
RestrictedKrbHost/WS01
HOST/WS01
RestrictedKrbHost/WS01.whoami.local
HOST/WS01.whoami.local
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{803A3F8F-A1C7-4D8B-BDB3-664CA62B4858}.png" alt=""><figcaption></figcaption></figure>
