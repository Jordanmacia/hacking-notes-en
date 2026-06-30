---
icon: terminal
---

# Sudo (awk) - Élévation de privilèges Linux

Si nous faisons la commande **sudo -l**, la politique apparaît ainsi

```bash
sudo -l
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231119223515.png" alt=""><figcaption></figcaption></figure></div>

Si nous exécutons avec **sudo awk** et qu'il l'accepte, cela signifie qu'il ne demandera pas de mot de passe et qu'il exécute la commande en tant que root :

<figure><img src="../../.gitbook/assets/Pasted image 20231119223759.png" alt=""><figcaption></figcaption></figure>

Recherchons sur la page [gtfonbins](https://gtfobins.github.io/) en filtrant par **awk** :

<figure><img src="../../.gitbook/assets/Pasted image 20231119224104.png" alt=""><figcaption></figcaption></figure>

Enfin, si nous exécutons la commande suivante, nous obtiendrons un **sh en tant que root** :

<figure><img src="../../.gitbook/assets/Pasted image 20231119224238.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/Pasted image 20231119224002.png" alt=""><figcaption></figcaption></figure>
