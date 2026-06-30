---
icon: face-woozy
---

# Empoisonnement du cache via un paramètre de requête non indexé

### Web cache poisoning via an unkeyed query parameter

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-unkeyed-param" %}

Ce laboratoire est vulnérable à une attaque de web cache poisoning car un paramètre de requête n’est pas inclus dans la clé de cache.\
Un utilisateur visite régulièrement la page d’accueil du site en utilisant Chrome.\
L’objectif est d’empoisonner le cache afin que la page d’accueil serve une réponse exécutant `alert(1)` dans le navigateur de la victime.

**Analyse initiale**

* En interceptant la réponse de la page racine, on observe la présence d’un lien **canonical**.
* Si l’on accède à l’URL avec un paramètre arbitraire, par exemple `/?hello`, la valeur est bien reflétée dans la réponse

<figure><img src="../../.gitbook/assets/{F524D9FB-B23A-4150-81DA-8F20E7419FC7}.png" alt=""><figcaption></figcaption></figure>

En injectant un payload comme :

```bash
/?test'/><script>alert(1)</script>
```

* le code HTML est interprété dans la réponse, mais aucune alerte ne s’exécute côté victime.

<figure><img src="../../.gitbook/assets/{734F33BC-EB04-480C-A19E-D18BE89A91C9}.png" alt=""><figcaption></figcaption></figure>

**Problème identifié**

Le cache considère chaque variation du paramètre `?test` comme une nouvelle entrée.\
Ainsi, à chaque changement de valeur, le cache est régénéré et l’empoisonnement ne persiste pas.

Cependant, certains paramètres sont **totalement ignorés** par la clé de cache :

* Leur nom et leur valeur ne sont pas pris en compte.
* La réponse mise en cache reste identique, même si leur valeur change.

**Identification du paramètre non indexé**

<figure><img src="../../.gitbook/assets/{01DA2100-8C27-4CB0-BFF0-3EFE3043FE34}.png" alt=""><figcaption></figcaption></figure>

À l’aide de **Param Miner** (fonction _Guess query parameters_), on identifie le paramètre `utm_content`.

<figure><img src="../../.gitbook/assets/{05D74FEB-B745-45BE-B1A4-CC31B5C89F63}.png" alt=""><figcaption></figcaption></figure>

* En testant différentes valeurs pour ce paramètre, on constate que le cache reste inchangé, confirmant qu’il n’est pas inclus dans la clé de cache.

<pre class="language-bash"><code class="lang-bash"><strong>/?utm_content=test
</strong></code></pre>

<figure><img src="../../.gitbook/assets/{39C0B55B-4D1C-4D05-9E2F-10064DBBE52C}.png" alt=""><figcaption></figcaption></figure>

**Exploitation**

On injecte alors le payload malveillant dans ce paramètre non indexé :

```bash
/?utm_content='/><script>alert(1)</script>
```

La réponse empoisonnée est stockée dans le cache et servie aux visiteurs suivants.

<figure><img src="../../.gitbook/assets/{B11F48CD-41CB-4DF8-8C99-A21C820C843B}.png" alt=""><figcaption></figcaption></figure>
