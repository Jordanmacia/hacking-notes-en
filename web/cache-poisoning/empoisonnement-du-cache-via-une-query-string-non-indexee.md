---
icon: face-woozy
---

# Empoisonnement du cache via une query string non indexée

### Web cache poisoning via an unkeyed query string

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-unkeyed-query" %}

Ce laboratoire présente une vulnérabilité d’empoisonnement du cache web due au fait que la **query string n’est pas prise en compte dans la clé de cache**. Un utilisateur légitime visite régulièrement la page d’accueil du site à l’aide de **Google Chrome**.

L’objectif est d’empoisonner la page d’accueil afin qu’elle renvoie une réponse contenant un **JavaScript exécutant `alert(1)`** dans le navigateur de la victime.

***

**Étape 1 : Interception de la page d’accueil**

On intercepte la requête vers la racine du site (`/`).\
Dans la réponse, on observe la présence d’un **lien canonical**, ce qui indique que certains éléments de l’URL peuvent être reflétés dans le HTML.

***

**Étape 2 : Test de la query string**

On ajoute une query string arbitraire à l’URL :

```bash
/?test
```

La valeur est bien **reprise dans la réponse**, ce qui confirme que la query string influence le contenu retourné.

<figure><img src="../../.gitbook/assets/{F4380530-5577-4C17-81E1-72A4F44209FD}.png" alt=""><figcaption></figcaption></figure>

**Étape 3 : Injection HTML**

On modifie ensuite la query string afin d’injecter du HTML :

```bash
/?test'/><h1>JORDAN</h1>
```

La balise `<h1>` est interprétée correctement par le navigateur, ce qui démontre une **injection HTML exploitable**.

<figure><img src="../../.gitbook/assets/{B9746F67-1733-44BE-9C4D-DE7C12128D48}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{A8006643-5C60-46F6-959E-A7C7195FB8BD}.png" alt=""><figcaption></figcaption></figure>

**Étape 4 : Injection JavaScript (empoisonnement du cache)**

On remplace l’injection HTML par un script JavaScript :

```bash
/?test'/><script>alert(1)</script>
```

La réponse contient désormais le script, qui est **exécuté par le navigateur**.

<figure><img src="../../.gitbook/assets/{789452C2-9E94-4AC9-B846-69E03388E23A}.png" alt=""><figcaption></figcaption></figure>

**Résultat**

Comme la query string n’est **pas incluse dans la clé de cache**, la réponse empoisonnée est stockée et servie aux autres utilisateurs visitant la page d’accueil.\
La victime déclenche alors automatiquement l’exécution de `alert(1)` lors de sa visite, ce qui valide l’exploitation du laboratoire.

<figure><img src="../../.gitbook/assets/{42C67203-FBC2-45CF-8CC8-6502A3A33DD4}.png" alt=""><figcaption></figcaption></figure>
