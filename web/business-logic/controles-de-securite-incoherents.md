---
icon: lightbulb
---

# Contrôles de sécurité incohérents

### Inconsistent security controls

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-inconsistent-security-controls" %}

**Objectif du laboratoire**

Ce laboratoire présente une faille de logique liée à des contrôles de sécurité incohérents.\
Des utilisateurs arbitraires peuvent accéder à des fonctionnalités administratives normalement réservées aux employés de l’entreprise.\
L’objectif est d’accéder au panneau d’administration et de supprimer l’utilisateur **carlos**.

**Observation initiale**

Lorsque l’on tente d’accéder directement à l’interface d’administration, le message suivant s’affiche :

> _Admin interface only available if logged in as a DontWannaCry user_

L’accès à `/admin` est donc restreint aux utilisateurs appartenant au domaine **DontWannaCry**.

<figure><img src="../../.gitbook/assets/image (221).png" alt=""><figcaption></figcaption></figure>

**Tentative d’inscription**

On procède à l’inscription d’un nouvel utilisateur en utilisant :

* **Nom d’utilisateur** : `DontWannaCry` (déjà existant)
* **Adresse email** : une adresse contrôlée par l’attaquant\
  `attacker@exploit-0a2500bc04ce231c81841ade012e0049.exploit-server.net`

<figure><img src="../../.gitbook/assets/image (224).png" alt=""><figcaption></figcaption></figure>

Après la soumission du formulaire, l’application indique :

> _Please check your emails for your account registration link_

<figure><img src="../../.gitbook/assets/image (225).png" alt=""><figcaption></figcaption></figure>

**Validation du compte**

Un email de confirmation est reçu avec un lien contenant un token.

{% embed url="https://0ac400f2044923b281a81b2300060028.web-security-academy.net/register?temp-registration-token=cnyBSoUY8zSqGW5HAwJ1SDZ7s7JvLRYP" %}

<figure><img src="../../.gitbook/assets/image (226).png" alt=""><figcaption></figcaption></figure>

Les identifiants utilisés sont alors :

* **Utilisateur** : `DontWannaCry`
* **Mot de passe** : `jordan`

La connexion fonctionne correctement.

<figure><img src="../../.gitbook/assets/image (227).png" alt=""><figcaption></figcaption></figure>

**Modification de l’adresse email**

Une fois connecté, on modifie l’adresse email du compte sans aucune validation supplémentaire, en utilisant :

```bash
jordan@dontwannacry.com
```

Aucun contrôle n’est effectué sur la légitimité de ce changement.

<figure><img src="../../.gitbook/assets/image (228).png" alt=""><figcaption></figcaption></figure>

**Accès à l’interface d’administration**

Après la modification de l’email, l’utilisateur est désormais considéré comme appartenant au domaine **DontWannaCry**.\
L’accès à l’interface `/admin` est alors autorisé.

<figure><img src="../../.gitbook/assets/image (229).png" alt=""><figcaption></figcaption></figure>
