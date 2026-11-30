---
hidden: true
icon: linux
---

# CozyHosting

{% embed url="https://app.hackthebox.com/machines/CozyHosting" %}

{% hint style="warning" %}
Skills

*
{% endhint %}

## Reconnaissance

espacede trvail&#x20;

{% code overflow="wrap" %}
```bash
ping -c 1 10.129.229.88

mkdir {nmap,content,script,exploit}
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3277).png" alt=""><figcaption></figcaption></figure>

scan nmap

{% code overflow="wrap" %}
```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 -vvv 10.129.229.88 -oG allPorts
```
{% endcode %}

hay el puerto 22,80&#x20;

<figure><img src="../../.gitbook/assets/image (3289).png" alt=""><figcaption></figcaption></figure>

vsmos a escnear las versiones

{% code overflow="wrap" %}
```bash
nmap -sCV -p22,80 10.129.229.88 -oN targeted
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3292).png" alt=""><figcaption></figcaption></figure>

vamos a poner este hosts al etc hostd

{% code overflow="wrap" %}
```bash
echo '10.129.229.88 cozyhosting.htb' >> /etc/hosts
```
{% endcode %}

y vemos esto en el puerto 80&#x20;

<figure><img src="../../.gitbook/assets/image (3314).png" alt=""><figcaption></figcaption></figure>

vemos que ppor detras usando java como lenguaje de programaciomn

<figure><img src="../../.gitbook/assets/image (3315).png" alt=""><figcaption></figcaption></figure>

entonces uno de los endpint a probar siemrpe es Spring Boot (Java) es actuator que nos devuelve esto

{% code overflow="wrap" %}
```bash
gobuster dir -w /usr/share/seclists/Discovery/Web-Content/Programming-Language-Specific/Java-Spring-Boot.txt -u http://cozyhosting.htb/ -t 100 --xl 0
```
{% endcode %}

y vemos estas rutas

{% code overflow="wrap" %}
```bash
actuator             (Status: 200) [Size: 634]
actuator/env/lang    (Status: 200) [Size: 487]
actuator/env         (Status: 200) [Size: 4957]
actuator/env/home    (Status: 200) [Size: 487]
actuator/env/path    (Status: 200) [Size: 487]
actuator/sessions    (Status: 200) [Size: 98]
admin                (Status: 401) [Size: 97]
actuator/health      (Status: 200) [Size: 15]
actuator/beans       (Status: 200) [Size: 127224]
actuator/mappings    (Status: 200) [Size: 9938]
```
{% endcode %}

si vmaos a actuator hay este json

{% code overflow="wrap" %}
```json
{
   "_links":{
      "self":{
         "href":"http://localhost:8080/actuator",
         "templated":false
      },
      "sessions":{
         "href":"http://localhost:8080/actuator/sessions",
         "templated":false
      },
      "beans":{
         "href":"http://localhost:8080/actuator/beans",
         "templated":false
      },
      "health":{
         "href":"http://localhost:8080/actuator/health",
         "templated":false
      },
      "health-path":{
         "href":"http://localhost:8080/actuator/health/{*path}",
         "templated":true
      },
      "env":{
         "href":"http://localhost:8080/actuator/env",
         "templated":false
      },
      "env-toMatch":{
         "href":"http://localhost:8080/actuator/env/{toMatch}",
         "templated":true
      },
      "mappings":{
         "href":"http://localhost:8080/actuator/mappings",
         "templated":false
      }
   }
}
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3316).png" alt=""><figcaption></figcaption></figure>

y en el endpoint de session hay dos cookies y el usuario kanderson

{% code overflow="wrap" %}
```bash
{
"2B14AFF0C992B29DC6EA196F4B9B1AB7":"UNAUTHORIZED",
"9570CBB231EFF6A00ACE054AA954FD03":"UNAUTHORIZED",
"6053EEC7CA629E0F5D42C9C7AE737064":"kanderson"
}
```
{% endcode %}

y vamos a hacer un cookie hijacking&#x20;

<figure><img src="../../.gitbook/assets/image (3318).png" alt=""><figcaption></figcaption></figure>

y estmoas conectado como este usuario&#x20;

<figure><img src="../../.gitbook/assets/image (3329).png" alt=""><figcaption></figcaption></figure>

y vemos que hay un apartado Include host into automatic patching y vemos que es para añdari un host al .ssh autorie dkeys&#x20;

<figure><img src="../../.gitbook/assets/image (3330).png" alt=""><figcaption></figcaption></figure>

si ponemos lo sigueitne en el hostname y el usernmae vacio

{% code overflow="wrap" %}
```
Hostname: 127.0.0.1
Username: 
```
{% endcode %}

nos devuelve este error

> usage: ssh \[-46AaCfGgKkMNnqsTtVvXxYy] \[-B bind\_interface]%20%20%20%20%20%20%20%20%20%20 \[-b bind\_address] \[-c cipher\_spec] \[-D \[bind\_address:]port]%20%20%20%20%20%20%20%20%20%20 \[-E log\_file] \[-e escape\_char] \[-F configfile] \[-I pkcs11]%20%20%20%20%20%20%20%20%20%20 \[-i identity\_file] \[-J \[user@]host\[:port]] \[-L address]%20%20%20%20%20%20%20%20%20%20 \[-l login\_name] \[-m mac\_spec] \[-O ctl\_cmd] \[-o option] \[-p port]%20%20%20%20%20%20%20%20%20%20 \[-Q query\_option] \[-R address] \[-S ctl\_path] \[-W host:port]%20%20%20%20%20%20%20%20%20%20 \[-w local\_tun\[:remote\_tun]] destination \[command \[argument ...]]

<figure><img src="../../.gitbook/assets/image (3331).png" alt=""><figcaption></figcaption></figure>

osea por detras se ecuta el commando ssh con los arguemntos que le damos&#x20;
