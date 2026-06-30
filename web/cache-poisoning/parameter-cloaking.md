---
icon: face-woozy
---

# Parameter Cloaking

### Parameter cloaking

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-param-cloaking" %}

Ce laboratoire est vulnérable au **web cache poisoning** car un paramètre spécifique est exclu de la clé de cache.\
De plus, il existe une **incohérence dans l’interprétation des paramètres** entre le système de cache et le back-end.\
Un utilisateur visite régulièrement la page d’accueil du site avec **Google Chrome**.

Objectif :\
Empoisonner le cache à l’aide de la technique de **parameter cloaking** afin d’exécuter `alert(1)` dans le navigateur de la victime.

**Observation initiale**

On remarque la présence du cookie suivant dans la requête :

```bash
Cookie: country=[object Object]
```

Dans la réponse du serveur, un script **geolocate** est chargé.\
Ce script utilise la valeur du cookie pour définir le pays de l’utilisateur côté client.

<figure><img src="../../.gitbook/assets/{D9BBC0AD-F7D9-4429-9D29-5FF0E36D48E1}.png" alt=""><figcaption></figcaption></figure>

**Identification du paramètre vulnérable**

À l’aide de **Param Miner (Guess query params)**, on détecte un comportement de **parameter cloaking**.

<figure><img src="../../.gitbook/assets/{59183D27-91D4-4A67-B37F-9A29856BD6AA}.png" alt=""><figcaption></figcaption></figure>

Le paramètre découvert est :

```bash
utm_content
```

<figure><img src="../../.gitbook/assets/{7A4C69CA-3BE9-4DCA-8BB2-47C9992BAB3D}.png" alt=""><figcaption></figcaption></figure>

Si l’on accède à l’URL suivante :

```bash
/?utm_content=z9qc51
```

<figure><img src="../../.gitbook/assets/{F8FDA3E8-345E-4BA2-8936-875627D058CE}.png" alt=""><figcaption></figcaption></figure>

On constate que :

* La valeur du paramètre peut être modifiée librement
* Le cache **n’est pas invalidé**
* La réponse reste identique pour les utilisateurs suivants

Cela confirme que `utm_content` est **exclu de la clé de cache**.

**Exploitation via le script geolocate**

Le script chargé par la page est :

```bash
/js/geolocate.js?callback=setCountryCookie
```

En ajoutant le paramètre ignoré par le cache :

```bash
/js/geolocate.js?callback=setCountryCookie=test?utm_content=z9111 
```

On observe que :

* La valeur `test` est reflétée dans la réponse
* Le cache reste inchangé

Cela indique que le back-end interprète les paramètres différemment du cache.

<figure><img src="../../.gitbook/assets/{8770FD66-DE7B-489B-918D-FD164C725FD0}.png" alt=""><figcaption></figcaption></figure>

**Injection par parameter cloaking**

On exploite cette différence de parsing en injectant un **second paramètre callback** masqué par `utm_content` :

```bash
/js/geolocate.js?callback=setCountryCookie&utm_content=z9111;callback=alert(1)
```

Résultat :

* Le cache considère toujours la requête comme identique

<figure><img src="../../.gitbook/assets/{E0C7D0B7-48EF-4AA5-89D4-C313340F619F}.png" alt=""><figcaption></figcaption></figure>

Le back-end interprète `callback=alert(1)` comme un nouveau paramètre valide

Le JavaScript généré exécute `alert(1)`

<figure><img src="../../.gitbook/assets/{8AB5CB75-F0E8-4DD7-B637-93BC769301E4}.png" alt=""><figcaption></figcaption></figure>
