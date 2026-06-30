---
icon: ticket
---

# AS-REP Roasting avec Wireshark

### Observation manuelle

Dans le lab, on peut capturer le trafic avec Wireshark pendant une tentative d’authentification.

On observe notamment :

```bash
AS-REQ
AS-REP
```

<figure><img src="../../.gitbook/assets/{6132E58F-EE11-4BDC-A7C9-F04B2A124A4F}.png" alt=""><figcaption></figcaption></figure>

Dans le paquet Kerberos, on peut analyser :

```bash
padata
padata-value
cipher
salt
```

<figure><img src="../../.gitbook/assets/{FEB3F6F8-0F32-44F5-9C43-D4FFD878F4A4}.png" alt=""><figcaption></figcaption></figure>

Ces valeurs peuvent servir à reconstruire un hash dans un format compatible avec John ou Hashcat.

<figure><img src="../../.gitbook/assets/{4BA06317-6918-4F5C-90EE-37E8215F8BDA}.png" alt=""><figcaption></figcaption></figure>

### Format Hashcat 19900

Pour certains cas liés à Kerberos pre-auth, Hashcat peut utiliser le mode :

```
19900
```

{% embed url="https://hashcat.net/wiki/doku.php?id=example_hashes" %}

<figure><img src="../../.gitbook/assets/{86797DC1-24E5-4962-A4EC-EE071997E113}.png" alt=""><figcaption></figcaption></figure>

Exemple de structure :

```
$krb5pa$18$utilisateur$DOMAINE$SALT$CIPHER
```

Exemple adapté au lab :

{% code overflow="wrap" %}
```bash
$krb5pa$18$Administrador$WHOAMI.LOCAL$WIN-D4TRD7S7IHPAdministrador$96c289009b05181bfd32062962740b1b1ce5f74eb12e0266cde74e81094661addab08c0c1a178882c91a0ed89ae4e0e68d2820b9cce69770
```
{% endcode %}

Ensuite, on peut lancer John :

{% code overflow="wrap" %}
```bash
john --wordlist=passwords.txt hash
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3285).png" alt=""><figcaption></figcaption></figure>
