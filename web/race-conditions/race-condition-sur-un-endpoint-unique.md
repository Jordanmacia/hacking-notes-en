---
icon: stopwatch
---

# Race condition sur un endpoint unique

### Single-endpoint race conditions

{% embed url="https://portswigger.net/web-security/race-conditions/lab-race-conditions-single-endpoint" %}

### Contexte du lab

La fonctionnalité de changement d’adresse e-mail contient une **condition de course** qui permet d’associer une adresse arbitraire à notre compte.

Un utilisateur avec l’adresse **carlos@ginandjuice.shop** a une **invitation en attente** pour devenir administrateur, mais il **n’a pas encore créé de compte**.\
Donc, si quelqu’un parvient à **revendiquer cette adresse**, il récupère automatiquement les **droits admin**.

### Objectif

1. Trouver une condition de course permettant de revendiquer une adresse e-mail arbitraire.
2. Changer l’e-mail du compte en **carlos@ginandjuice.shop**.
3. Accéder au **panneau d’administration**.
4. Supprimer l’utilisateur **carlos**.

Identifiants fournis : **wiener:peter**\
Accès à un client mail pour les adresses **@exploit-…exploit-server.net**.

### Observation du flux “normal” (changement d’e-mail)

On tente d’abord de changer l’e-mail vers une adresse contrôlée :

* Nouvelle adresse :\
  `wiener@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net`

<figure><img src="../../.gitbook/assets/{B9965F27-F99E-4E23-9E7D-9F2E94C7F043}.png" alt=""><figcaption></figcaption></figure>

Réponse de l’application :

> “Please click the link in your email to confirm the change of e-mail to …”

<figure><img src="../../.gitbook/assets/{B366E8CE-D8D9-4D46-942E-63B9BB8FE44B}.png" alt=""><figcaption></figcaption></figure>

Un e-mail arrive avec un lien de confirmation, par exemple :\
`/confirm-email?user=wiener&token=ob0dI7AMlwX2Y2uw`

Une fois le lien cliqué :

> “Your email has been successfully updated”

<figure><img src="../../.gitbook/assets/{5AB7B670-A429-47DB-A72F-80B5111784B6}.png" alt=""><figcaption></figcaption></figure>

Derrière, la requête ressemble à :

```bash
email=wiener%40exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
```

### Test en rafale (sans course)

On envoie plusieurs requêtes “change email” avec des e-mails différents (test1, test2, … test20), chacune séparée, et les confirmations reçues correspondent bien aux adresses demandées.

<figure><img src="../../.gitbook/assets/{B58C2B7C-B60C-4F1F-829B-5096C98DAC0A}.png" alt=""><figcaption></figcaption></figure>

```bash
email=test1@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test2@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test3@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test4@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test5@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test6@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test7@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
email=test8@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
.....
email=test20@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
```

<figure><img src="../../.gitbook/assets/{9FCBD891-6314-4A27-BB9C-4E2E9E301C6F}.png" alt=""><figcaption></figcaption></figure>

Mais quand on exécute ces mêmes requêtes **en parallèle**, un comportement inattendu apparaît : on reçoit parfois des confirmations qui ne correspondent pas au bon destinataire.

<figure><img src="../../.gitbook/assets/{C1955487-7C79-46C5-AA7F-4E5AB76649ED}.png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (87).png" alt=""><figcaption></figcaption></figure>

### Analyse de la condition de course

Le comportement observé suggère un traitement en **deux phases** :

1. Une phase qui **prépare/rédige** l’e-mail de confirmation
2. Une phase qui **détermine à quelle adresse** l’e-mail est envoyé

En envoyant un lot de requêtes en parallèle, on arrive à “croiser” ces deux phases : le contenu d’un e-mail peut être associé à une autre adresse de destination.

Principe : envoyer en parallèle un mix de requêtes contenant :

Une partie avec :

```bash
email=carlos@ginandjuice.shop&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
```

L’autre partie avec une adresse contrôlée :

```bash
email=test@exploit-0a10009b04efd21981a1bafc0102005d.exploit-server.net&csrf=UoUvroZsYvL6IJPN7GKumJSoEuLFdBYk
```

Résultat : on reçoit un e-mail indiquant :

> “To confirm your email change to **carlos@ginandjuice.shop**, click the link below”

<figure><img src="../../.gitbook/assets/{F5E0B96B-0ACE-47EE-8C3F-E268A7538D29}.png" alt=""><figcaption></figcaption></figure>

Donc on obtient le **lien de confirmation** pour l’adresse de Carlos et on peut finaliser le changement d’e-mail vers **carlos@ginandjuice.shop**.

<figure><img src="../../.gitbook/assets/{A07FCA9E-56F0-4753-BA33-FF61670FA998}.png" alt=""><figcaption></figcaption></figure>
