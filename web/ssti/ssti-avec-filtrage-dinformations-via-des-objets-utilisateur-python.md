---
icon: brackets-curly
---

# SSTI avec filtrage d'informations via des objets utilisateur (python)

### Server-side template injection with information disclosure via user-supplied objects

{% embed url="https://portswigger.net/web-security/server-side-template-injection/exploiting/lab-server-side-template-injection-with-information-disclosure-via-user-supplied-objects" %}

Objectif du lab : exploiter une SSTI provoquée par la manière dont un objet est passé au template, afin de récupérer des données sensibles, en particulier la clé secrète du framework.\
On dispose d’un compte : `content-manager : C0nt3ntM4n4g3r`.

#### Analyse et identification de la SSTI

On commence par provoquer une erreur dans le moteur de template avec l’expression suivante :

```
{{}}
```

<figure><img src="../../.gitbook/assets/image (297).png" alt=""><figcaption></figcaption></figure>

* Cela permet de confirmer qu’on peut injecter du code de template côté serveur.

{% embed url="https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Server%20Side%20Template%20Injection/Python.md#django---basic-injection" %}

On essaie ensuite d’afficher davantage d’informations de débogage en injectant :\
`{% debug %}`

```python
{% debug %}
```

* Cependant, aucune information intéressante ou sensible n’apparaît dans la sortie.

<figure><img src="../../.gitbook/assets/image (298).png" alt=""><figcaption></figcaption></figure>

#### Récupération de la clé secrète

* Comme l’objet passé au template donne accès à la configuration, on tente de lire directement la clé secrète du framework via les paramètres :\
  `{{settings.SECRET_KEY}}`

```python
{{settings.SECRET_KEY}}
```

<figure><img src="../../.gitbook/assets/image (299).png" alt=""><figcaption></figcaption></figure>

* Cette expression révèle la **secret key** utilisée par le framework.

On soumet alors cette valeur au laboratoire pour le valider.
