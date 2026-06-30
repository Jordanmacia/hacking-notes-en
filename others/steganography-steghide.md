---
icon: image
---

# Stéganographie - Steghide

{% hint style="info" %}
La stéganographie est la technique consistant à dissimuler une information sensible dans un media de couverture d'apparence anodine, qui n'éveillera pas les soupçons même s'il est à la vue de tous : seul un destinataire légitime saura qu'il y a là une information pour lui.
{% endhint %}

### **Analyse de stéganographie avec Steghide**

Nous enregistrons l'image et l’analysons :

1. Vérification si l’image contient des données cachées :

<figure><img src="../.gitbook/assets/{BF3E2B46-EBEB-41D5-AB60-F14D12C229A1}.png" alt=""><figcaption></figcaption></figure>

Vérification si l’image contient des données cachées :

```bash
steghide info image.jpg
```

<figure><img src="../.gitbook/assets/{B61AC2D5-D35E-4808-9E7E-C44BA34BA105}.png" alt="" width="563"><figcaption></figcaption></figure>

Extraction des données cachées :

```bash
steghide extract -sf image.jpg
```

<figure><img src="../.gitbook/assets/{1ED250B8-3960-43F4-A11F-9FCC21581E8B}.png" alt="" width="563"><figcaption></figcaption></figure>
