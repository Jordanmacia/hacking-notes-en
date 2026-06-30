---
icon: terminal
---

# SSH - Création clé id\_rsa

Nous générons une nouvelle clé SSH en utilisant la commande suivante :

{% code overflow="wrap" %}
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{AA9D8671-4A32-4556-A9F3-3289AB78EC50}.png" alt=""><figcaption></figcaption></figure>

Nous modifions ensuite le fichier `authorized_keys` pour y ajouter notre clé publique :

{% code overflow="wrap" %}
```bash
echo "YOU KEY" | tee -a ~/.ssh/authorized_keys
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (761).png" alt=""><figcaption></figcaption></figure>

Nous nous connectons ensuite à la machine cible en utilisant SSH :

```bash
ssh ilya@backfire.htb
```

<figure><img src="../../.gitbook/assets/image (762).png" alt=""><figcaption></figcaption></figure>
