---
icon: magnifying-glass
noIndex: true
---


# Skills assessment

## Skills Assessment

To complete this Skills Assessment, you will need to apply the multitude of tools and techniques showcased throughout this module. All fuzzing can be completed using the `common.txt` SecLists Wordlist, found at `/usr/share/seclists/Discovery/Web-Content` on Pwnbox, or via the SecLists GitHub.

<details>

<summary>After completing all steps in the assessment, you will be presented with a page that contains a flag in the format of HTB{...}. What is that flag?</summary>

{% code overflow="wrap" %}
```bash
ffuf -t 100 -w /usr/share/SecLists/Discovery/Web-Content/common.txt -u http://154.57.164.61:32318/FUZZ -e .php,.html,.txt,.bak,.js -recursion -recursion-depth 2 -rate 500
```
{% endcode %}

* admin/panel.php

{% code overflow="wrap" %}
```bash
ffuf -t 100 -w /usr/share/SecLists/Discovery/Web-Content/common.txt -u "http://154.57.164.61:32318/admin/panel.php?accessID=FUZZ" -fs 58
```
{% endcode %}

* getaccess
  * fuzzing\_fun.htb

{% code overflow="wrap" %}
```bash
gobuster vhost -w /usr/share/SecLists/Discovery/Web-Content/common.txt --append-domain -u "http://fuzzing_fun.htb:32318/" -t 100 -xs 403,400
```
{% endcode %}

* hidden.fuzzing\_fun.htb
  * ```
    godeep
    ```

{% code overflow="wrap" %}
```bash
ffuf -t 100 -w /usr/share/SecLists/Discovery/Web-Content/common.txt -u "http://hidden.fuzzing_fun.htb:32318/godeep/FUZZ"                             
```
{% endcode %}

* ```
  stoneedge
  ```

{% code overflow="wrap" %}
```bash
ffuf -t 100 -w /usr/share/SecLists/Discovery/Web-Content/common.txt -u "http://hidden.fuzzing_fun.htb:32318/godeep/stoneedge/FUZZ" -e .php,.html,.txt,.bak,.js -recursion -recursion-depth 2 -rate 500
```
{% endcode %}

* [http://hidden.fuzzing\_fun.htb:32318/godeep/stoneedge/bbclone/typo3/](http://hidden.fuzzing_fun.htb:32318/godeep/stoneedge/bbclone/typo3/)
  * HTB{w3b\_fuzz1ng\_sk1lls}

</details>
