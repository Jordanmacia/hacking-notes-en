---
hidden: true
icon: microsoft
---

# Flight

{% embed url="https://app.hackthebox.com/machines/Flight" %}

{% hint style="warning" %}
**Skills:**

*
{% endhint %}

## Reconnaissance&#x20;

espacio de trabajo creacion

{% code overflow="wrap" %}
```bash
mkdir {nmap,content,script,exploit}

ping -c 1 10.129.228.128
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (2522).png" alt=""><figcaption></figcaption></figure>

scan nmap&#x20;

{% code overflow="wrap" %}
```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 -vvv 10.129.228.120 -oG allPorts
```
{% endcode %}

> 53,80,135,139,445,464,49673,49674

<figure><img src="../../.gitbook/assets/image (2526).png" alt=""><figcaption></figcaption></figure>

scan version nmap&#x20;

{% code overflow="wrap" %}
```bash
nmap -sCV -Pn -p53,80,135,139,445,464,49673,49674 10.129.228.120 -oN targeted
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (2527).png" alt=""><figcaption></figcaption></figure>

vemos que el dominio es flight.htb

{% code overflow="wrap" %}
```bash
nxc smb 10.129.228.120
```
{% endcode %}

lo añadimos al etc hosts

{% code overflow="wrap" %}
```bash
echo '10.129.228.120 flight.htb' >> /etc/hosts
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (2548).png" alt=""><figcaption></figcaption></figure>

vemos que en flight.htb no parece haber nada interesante&#x20;

<figure><img src="../../.gitbook/assets/image (2558).png" alt=""><figcaption></figcaption></figure>

vamos a hacer brute force de subdomains y nos encunetra school

{% code overflow="wrap" %}
```bash
gobuster vhost -u "flight.htb" -w `fzf-wordlists` --append-domain -t 50
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (2550).png" alt=""><figcaption></figcaption></figure>

lo añadimos tambien&#x20;

{% code overflow="wrap" %}
```bash
echo '10.129.228.120 school.flight.htb flight.htb' >> /etc/hosts
```
{% endcode %}

y vemos que la pagina hay esto&#x20;

<figure><img src="../../.gitbook/assets/image (2567).png" alt=""><figcaption></figcaption></figure>

y vemos que hay un parametro view que apunta la pagina que queremos ver

{% code overflow="wrap" %}
```bash
index.php?view=about.html
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (2614).png" alt=""><figcaption></figcaption></figure>
