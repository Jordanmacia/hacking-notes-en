---
icon: key
---

# Brute-forçage d’un cookie de session persistante

### Brute-forcing a stay-logged-in cookie

{% embed url="https://portswigger.net/web-security/authentication/other-mechanisms/lab-brute-forcing-a-stay-logged-in-cookie" %}

Ce laboratoire permet aux utilisateurs de rester connectés même après avoir fermé leur navigateur. Le cookie utilisé pour cette fonctionnalité est vulnérable au brute-force.\
Pour résoudre le lab, il faut brute-forcer le cookie de Carlos afin d’accéder à sa page _My account_.

**Identifiants fournis :** `wiener:peter`\
**Nom de la victime :** `carlos`

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

### **Analyse du mécanisme “Stay logged in”**

Lorsqu’on coche l’option de reconnexion automatique, la requête suivante est envoyée :

```bash
username=wiener&password=peter&stay-logged-in=on
```

<figure><img src="../../.gitbook/assets/{8D6D842C-F790-48A4-AC29-DCAC18AD2362}.png" alt=""><figcaption></figcaption></figure>

Le serveur renvoie alors un cookie nommé **stay-logged-in**, dont le contenu est encodé en Base64 :

```bash
d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw
```

<figure><img src="../../.gitbook/assets/{469300F7-6C16-42BF-BFBF-D1F5254966AE}.png" alt=""><figcaption></figcaption></figure>

Après décodage, on obtient :

```bash
wiener:51dc30ddc473d43a6011e9ebba6ca770
```

<figure><img src="../../.gitbook/assets/{A01AF79D-B838-4252-9A86-46AF6B0F52A7}.png" alt=""><figcaption></figcaption></figure>

La structure du cookie est donc :

{% embed url="https://crackstation.net/" %}

En vérifiant le hash via CrackStation, on découvre qu'il correspond à la valeur **peter** en MD5.

<figure><img src="../../.gitbook/assets/{D57F01BA-3A29-45F7-941E-1FB71CEC1E8A}.png" alt=""><figcaption></figcaption></figure>

### **Mise en place du brute-force**

1. Envoyer la requête contenant le cookie au **Burp Intruder** et sélectionner la valeur du cookie comme zone d’injection.

<figure><img src="../../.gitbook/assets/{76698D2C-E70F-4B1E-9243-AD759C812CBE}.png" alt=""><figcaption></figcaption></figure>

Dans _Payload Processing_ :

* ajouter une transformation générant un hash **MD5** ;

<figure><img src="../../.gitbook/assets/{37EC0F27-0B9F-452D-A041-F54DCC9686B5}.png" alt=""><figcaption></figcaption></figure>

* ajouter un préfixe : `carlos:`

<figure><img src="../../.gitbook/assets/{31EB1BB3-3F24-4857-8A42-9EB6DD7560B6}.png" alt=""><figcaption></figcaption></figure>

* encoder le tout en **Base64**.

<figure><img src="../../.gitbook/assets/{66EDA515-67B1-4141-9D92-0F5468F7B5AB}.png" alt=""><figcaption></figcaption></figure>

1. Charger la liste de mots de passe dans _Payload Settings_.

<figure><img src="../../.gitbook/assets/{384D96E6-8DA0-471A-B2E9-6322A26999EB}.png" alt=""><figcaption></figcaption></figure>

Lors de l’attaque, une réponse **200** indique le bon cookie pour Carlos.

<figure><img src="../../.gitbook/assets/{2EF935E2-69B3-4161-9DAA-A69B9D416457}.png" alt=""><figcaption></figcaption></figure>

Le cookie obtenu est :

```bash
Y2FybG9zOjdkOGJjNWYxYThkMzc4N2QwNmVmMTFjOTdkNDY1NWRm
```

Décodage

{% code overflow="wrap" %}
```bash
echo -n "Y2FybG9zOjdkOGJjNWYxYThkMzc4N2QwNmVmMTFjOTdkNDY1NWRm" | base64 -d ;echo
```
{% endcode %}

* carlos:7d8bc5f1a8d3787d06ef11c97d4655df

En vérifiant ce hash sur CrackStation, on trouve que le mot de passe associé est **taylor**.

<figure><img src="../../.gitbook/assets/{C16A22DF-86A3-40CA-8F61-B58E8B3F5D69}.png" alt=""><figcaption></figcaption></figure>
