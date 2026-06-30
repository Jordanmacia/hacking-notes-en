---
icon: user-lock
---

# ID utilisateur contrôlé par paramètre (GUID imprévisible)

#### ID de usuario controlado por parámetro

{% embed url="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids" %}

Ce laboratoire présente une **élévation horizontale de privilèges** sur la page du compte utilisateur.\
La particularité es que **les utilisateurs sont identifiés par des GUID**, c’est-à-dire des identifiants longs et aléatoires, par exemple :

```bash
9e2f3fc0-7035-48ed-ad6d-f643690c7b9d
```

Après s’être connecté avec le compte **wiener:peter**, on peut voir son propre GUID dans la section _My account_.

<figure><img src="../../.gitbook/assets/image (268).png" alt=""><figcaption></figcaption></figure>

#### **Récupération des GUID via les publications**

En parcourant le site, on retrouve dans les **publications visibles** les GUID d'autres utilisateurs :

* Le GUID de l’administrateur apparaît sur l’un de ses posts.

<figure><img src="../../.gitbook/assets/image (269).png" alt=""><figcaption></figcaption></figure>

De la même manière, on peut récupérer le GUID de **carlos**.

<figure><img src="../../.gitbook/assets/image (270).png" alt=""><figcaption></figcaption></figure>

```bash
?userId=5abc76d3-7763-4be9-83d1-c6181bcdf0b5
```

#### **Exploitation : accès au compte de Carlos**

La page du compte est accessible via un paramètre contrôlable :

```bash
my-account?id=5abc76d3-7763-4be9-83d1-c6181bcdf0b5
```

En remplaçant simplement notre GUID par celui de **carlos**, on obtient son compte :

<figure><img src="../../.gitbook/assets/image (271).png" alt=""><figcaption></figcaption></figure>
