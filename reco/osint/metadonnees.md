---
icon: image
---

# Métadonnées

## Localisation de photographies par métadonnées :

### Exiftool: <a href="#exiftool" id="exiftool"></a>

{% hint style="info" %}
Exiftool est un outil puissant qui permet d'analyser et d'extraire les métadonnées intégrées dans les fichiers multimédias, comme les photographies. Ces métadonnées peuvent inclure des détails techniques (comme la résolution et le modèle de l'appareil photo) ainsi que des données de localisation (coordonnées GPS) si l'appareil ayant pris la photo avait la géolocalisation activée.
{% endhint %}

{% embed url="https://github.com/exiftool/exiftool" %}

Pour analyser un fichier image, utilisez la commande suivante :

```bash
exiftool <File>
```

Si la photo contient des informations de géolocalisation, les résultats afficheront des champs comme :

* **GPS Latitude :** Latitude
* **GPS Longitude :** Longitude
* **GPS Altitude :** Altitude

<figure><img src="../../.gitbook/assets/image (1090).png" alt=""><figcaption></figcaption></figure>

Avec ces coordonnées, il est possible d’identifier l’endroit exact où la photo a été prise en les saisissant dans des plateformes comme Google Maps.

<figure><img src="../../.gitbook/assets/image (1091).png" alt=""><figcaption></figcaption></figure>

## Informations via des images:

{% hint style="info" %}
Les images peuvent également être utilisées pour effectuer des recherches inversées et obtenir des informations supplémentaires, comme leur origine ou le lieu où elles ont été publiées. Ces outils sont utiles pour les enquêtes et les analyses.
{% endhint %}

### Google Images:

{% embed url="https://images.google.com/" %}

> Google propose un outil gratuit pour effectuer des recherches inversées via des images. Simple d’utilisation, il permet de trouver des instances similaires d’une photographie sur Internet. Une liste de sites web contenant l’image exacte ou des versions similaires est affichée.

<figure><img src="../../.gitbook/assets/{AAE070C6-8A32-4668-BFBA-6CAD2E61594B}.png" alt=""><figcaption></figcaption></figure>

### TinEye :

> [TinEye ](https://tineye.com/)est une plateforme avancée dédiée à la recherche inversée, spécialisée dans le suivi des images sur le web. Elle est reconnue pour sa précision dans l’identification des sources originales.

<figure><img src="../../.gitbook/assets/{11BEF53C-3570-44B7-936B-D5562FA1C439}.png" alt=""><figcaption></figcaption></figure>

### Yandex:

> [Yandex](https://yandex.com/), un moteur de recherche russe, propose un outil avancé de recherche inversée qui associe des images similaires à des descriptions automatiques générées par intelligence artificielle.

<figure><img src="../../.gitbook/assets/{ABAD8591-662F-4028-8A03-C428A0E7958C}.png" alt=""><figcaption></figcaption></figure>

## Reconnaissance faciale de personnes

{% hint style="info" %}
Reconnaître des visages dans des images est un cas d’usage fréquent dans les enquêtes. Des outils spécialisés comme **PimEyes** permettent de rechercher des photographies de personnes sur le web.
{% endhint %}

### Pimeyes

> Ce [logiciel ](https://pimeyes.com/)utilise l’intelligence artificielle pour retrouver des photos liées à une personne à partir de son visage. Il s’agit d’un outil puissant pour la reconnaissance faciale.

<figure><img src="../../.gitbook/assets/{1A5C4309-CE26-4909-B43F-4DFF764E86DF}.png" alt=""><figcaption></figcaption></figure>
