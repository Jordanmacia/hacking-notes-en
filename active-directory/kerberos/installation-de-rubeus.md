---
icon: ticket
---

# Installation de Rubeus

### Objectif

**Rubeus** est un outil Windows utilisé pour interagir avec Kerberos.

{% embed url="https://github.com/GhostPack/Rubeus#compile-instructions" %}

Il permet notamment de faire :

* AS-REP Roasting ;
* Kerberoasting ;
* manipulation de tickets ;
* extraction d’informations Kerberos ;
* demandes de tickets.

### Compilation

Dans ton lab, Rubeus est compilé avec :

```
Visual Studio 2019
```

Étapes générales :

1. installer Visual Studio 2019 ;
2. installer les composants .NET nécessaires ;
3. ouvrir le projet Rubeus dans Visual Studio ;
4. compiler le projet ;
5. récupérer l’exécutable généré.

{% embed url="https://visualstudio.microsoft.com/thank-you-downloading-visual-studio/" %}

Chemin de sortie dans ton lab :

```bash
C:\Users\user1\Desktop\Rubeus-master\Rubeus\bin\Debug\Rubeus.exe
```

<figure><img src="../../.gitbook/assets/{335B9171-D1AA-4C9A-90FE-C460EFCBCEAE}.png" alt=""><figcaption></figcaption></figure>

### Test de fonctionnement

Avant l’exécution, dans le lab, l’antivirus peut bloquer l’outil.

Test :

{% code overflow="wrap" %}
```bash
.\Rubeus.exe -h
```
{% endcode %}

Si l’aide s’affiche, l’outil fonctionne correctement.

<figure><img src="../../.gitbook/assets/{6EE80D8A-929C-4F0F-89EE-1DD3C8402E91}.png" alt=""><figcaption></figcaption></figure>
