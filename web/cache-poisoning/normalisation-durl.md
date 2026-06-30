---
icon: face-woozy
---

# Normalisation d’URL

### URL normalization

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-normalization" %}

Ce laboratoire contient une vulnérabilité **XSS** qui n’est pas exploitable directement, car le navigateur applique un **encodage d’URL** automatique.\
On doit donc tirer parti du **processus de normalisation d’URL du cache** pour exploiter cette faille.

L’objectif est d’injecter un payload qui exécute `alert(1)` dans le navigateur de la victime, puis de lui fournir l’URL malveillante.

<figure><img src="../../.gitbook/assets/{52591DD1-9E12-45A2-812C-3E47D549F1AB}.png" alt=""><figcaption></figcaption></figure>

#### 1) Identification du point d’injection

Lorsque l’on accède à une page inexistante (par exemple `/test`), le site renvoie une **page d’erreur** qui réutilise le chemin demandé dans la réponse HTML.

On observe que si l’on ferme une balise HTML et que l’on injecte un script, celui-ci est interprété :

```javascript
/test</p><script>alert(1)</script> 
```

<figure><img src="../../.gitbook/assets/{ACB59D9B-3776-4314-A88D-599A8DC970A4}.png" alt=""><figcaption></figcaption></figure>

#### 2) Problème rencontré

Si l’on saisit directement cette URL dans le navigateur, le payload **n’est pas exécuté**.\
La raison est que le navigateur **encode automatiquement** les caractères spéciaux (`<`, `>`, `/`, etc.), ce qui empêche l’exécution du script.

<figure><img src="../../.gitbook/assets/{3A9DB60A-3A74-4826-80B7-FB0F49F6D1A2}.png" alt=""><figcaption></figcaption></figure>

#### 3) Exploitation via la normalisation du cache

Pour contourner cette protection, on utilise le **cache** :

* On envoie la requête malveillante via **Burp Suite**, sans passer par la barre d’adresse du navigateur.
* Le cache **normalise** l’URL et stocke la réponse associée.
* La réponse mise en cache contient alors le payload **non encodé**.

#### 4) Déclenchement de la XSS

Une fois la réponse empoisonnée dans le cache :

* On fournit l’URL à la victime.
* Le cache lui renvoie la version normalisée de la page.
* Le script est interprété et `alert(1)` s’exécute dans le navigateur de la victime.

<figure><img src="../../.gitbook/assets/{2A6C09FF-C1B0-4EAB-A5E8-A248B6FB611F}.png" alt="" width="507"><figcaption></figcaption></figure>
