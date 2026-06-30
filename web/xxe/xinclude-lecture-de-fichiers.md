---
icon: file-code
---

# XInclude — lecture de fichiers

### Exploiting XInclude to retrieve files

{% embed url="https://portswigger.net/web-security/xxe/lab-xinclude-attack" %}

Le laboratoire possède une fonctionnalité **Check stock** qui insère l'entrée fournie par l'utilisateur dans un document XML côté serveur, puis l'analyse. Vous ne contrôlez pas l'intégralité du document XML, donc il est impossible de définir une DTD pour un XXE classique.

Exploiter **XInclude** pour récupérer le contenu du fichier **/etc/passwd** en injectant une inclusion XInclude qui sera résolue par le parseur côté serveur.

* Paramètres envoyés initialement : `productId=1&storeId=1`.

```php
productId=1&storeId=1
```

* Vérification : la valeur de `productId` est réintégrée et analysée par le serveur. Par exemple `productId=test&storeId=1` est interprété et reflété.

```
productId=test&storeId=1
```

<figure><img src="../../.gitbook/assets/{235A9544-6E3B-4CD1-BB05-A2504926ACEB}.png" alt=""><figcaption></figcaption></figure>

{% embed url="https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/XXE%20Injection#xinclude-attacks" %}

Injection d'une inclusion XInclude dans `productId` pour forcer la lecture d'un fichier local.

```xml
<foo xmlns:xi="http://www.w3.org/2001/XInclude">
<xi:include parse="text" href="file:///etc/passwd"/></foo>
```

Exemple de paramètre envoyé :

```xml
productId=<foo xmlns:xi="http://www.w3.org/2001/XInclude">
<xi:include parse="text" href="file:///etc/passwd"/></foo>&storeId=1
```

Le parseur interprète l'inclusion XInclude et intègre le contenu de `/etc/passwd` dans le document analysé — la valeur fournie dans `productId` est donc traitée et le fichier est lu.

<figure><img src="../../.gitbook/assets/{892DA09C-F2B4-4560-AFF3-1797CF9AA322}.png" alt=""><figcaption></figcaption></figure>
