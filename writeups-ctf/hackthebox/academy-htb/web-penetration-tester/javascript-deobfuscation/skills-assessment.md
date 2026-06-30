---
icon: code
noIndex: true
---


# Skills assessment

During our Penetration Test, we came across a web server that contains JavaScript and APIs. We need to determine their functionality to understand how it can negatively affect our customer.

<br>

<details>

<summary>Try to study the HTML code of the webpage, and identify used JavaScript code within it. What is the name of the JavaScript file being used?</summary>

{% code overflow="wrap" %}
```
curl -s http://154.57.164.67:30750/ | grep "<script"
```
{% endcode %}

* api.min.js

</details>

<details>

<summary>Once you find the JavaScript code, try to run it to see if it does any interesting functions. Did you get something in return?</summary>

* HTB{j4v45cr1p7\_3num3r4710n\_15\_k3y}

</details>

<details>

<summary>As you may have noticed, the JavaScript code is obfuscated. Try applying the skills you learned in this module to deobfuscate the code, and retrieve the 'flag' variable.</summary>

* HTB{n3v3r\_run\_0bfu5c473d\_c0d3!}

</details>

<details>

<summary>Try to Analyze the deobfuscated JavaScript code, and understand its main functionality. Once you do, try to replicate what it's doing to get a secret key. What is the key?</summary>

{% code overflow="wrap" %}
```bash
curl -s -X POST http://154.57.164.67:30750/keys.php
```
{% endcode %}

* 4150495f70336e5f37333537316e365f31355f66756e

</details>

<details>

<summary>Once you have the secret key, try to decide it's encoding method, and decode it. Then send a 'POST' request to the same previous page with the decoded key as "key=DECODED_KEY". What is the flag you got?</summary>

{% code overflow="wrap" %}
```bash
echo "4150495f70336e5f37333537316e365f31355f66756e" | xxd -r -p
```
{% endcode %}

{% code overflow="wrap" %}
```bash
curl -s -X POST http://154.57.164.67:30750/keys.php -d "key=API_p3n_73571n6_15_fun"
```
{% endcode %}

* HTB{r34dy\_70\_h4ck\_my\_w4y\_1n\_2\_HTB}

</details>
