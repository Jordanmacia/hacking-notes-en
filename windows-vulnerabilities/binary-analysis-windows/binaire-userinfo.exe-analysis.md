---
description: >-
  Analyser UserInfo.exe avec dnSpy pour comprendre son comportement et extraire
  des secrets.
icon: file-code
---

# Analyse du binaire UserInfo.exe

{% hint style="info" %}
Cette note montre une approche simple d'analyse d'un binaire Windows `.NET`: exécution contrôlée, observation de la fonctionnalité, puis inspection avec dnSpy pour retrouver des informations sensibles.
{% endhint %}

## Préparation

Préparer l'environnement de lab, transférer l'archive et configurer la résolution de noms si nécessaire.

<figure><img src="../../.gitbook/assets/image (1532).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1533).png" alt=""><figcaption></figcaption></figure>

## Exécution contrôlée

```powershell
.\UserInfo.exe find -first * -last *
```

<figure><img src="../../.gitbook/assets/image (1534).png" alt=""><figcaption></figcaption></figure>

## Analyse avec dnSpy

{% embed url="https://github.com/dnSpy/dnSpy" %}

<figure><img src="../../.gitbook/assets/image (1535).png" alt=""><figcaption></figcaption></figure>

Rechercher les chaînes, fonctions d'authentification, endpoints et secrets en clair.

<figure><img src="../../.gitbook/assets/image (1537).png" alt=""><figcaption></figcaption></figure>

Placer un point d'arrêt sur la zone où le secret devient lisible.

<figure><img src="../../.gitbook/assets/image (1538).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1539).png" alt=""><figcaption></figcaption></figure>

## À retenir

* Les binaires `.NET` sont souvent faciles à décompiler.
* Les secrets codés en dur doivent être traités comme compromis.
* L'analyse statique doit être complétée par une exécution contrôlée en lab.
