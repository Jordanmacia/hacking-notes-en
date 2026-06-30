---
icon: image
---

# Images Depix

Nous localisons le fichier PDF : `Using OpenVAS.pdf`.

<figure><img src="../.gitbook/assets/image (2256).png" alt="" width="563"><figcaption></figcaption></figure>

À l'ouverture de ce fichier, nous découvrons le mot de passe pixelisé pour le compte administrateur

<figure><img src="../.gitbook/assets/image (2258).png" alt=""><figcaption></figcaption></figure>

### Décryptage du mot de passe :

Pour déchiffrer le mot de passe masqué, nous utilisons le logiciel Depix :

{% embed url="https://github.com/spipm/Depix" %}

<figure><img src="../.gitbook/assets/image (2261).png" alt=""><figcaption></figcaption></figure>

```bash
git clone https://github.com/spipm/Depix
cd Depix
```

Ensuite, nous exécutons la commande :

```bash
python3 depix.py \
    -p pixel.png \
    -s images/searchimages/debruinseq_notepad_Windows10_closeAndSpaced.png \
    -o /home/jordan/Desktop/password.png
```

<figure><img src="../.gitbook/assets/image (2260).png" alt=""><figcaption></figcaption></figure>

Le mot de passe déchiffré est :

<figure><img src="../.gitbook/assets/image (2265).png" alt=""><figcaption></figcaption></figure>

`sidefromsidetheothersidesidefromsidetheotherside`

Nous nous connectons en tant qu'utilisateur root avec ce mot de passe.

<figure><img src="../.gitbook/assets/image (2262).png" alt="" width="554"><figcaption></figcaption></figure>
