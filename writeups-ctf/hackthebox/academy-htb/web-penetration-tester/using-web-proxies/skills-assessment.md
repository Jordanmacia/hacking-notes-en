---
icon: shield-halved
noIndex: true
---


# Skills assessment

Skills Assessment - Using Web Proxies

We are performing internal penetration testing for a local company. As you come across their internal web applications, you are presented with different situations where Burp/ZAP may be helpful. Read each of the scenarios in the questions below, and determine the features that would be the most useful for each case. Then, use it to help you in reaching the specified goal.

<details>

<summary>The /lucky.php page has a button that appears to be disabled. Try to enable the button, and then click it to get the flag.</summary>

```bash
HTB{d154bl3d_bu770n5_w0n7_570p_m3}
```

<figure><img src="../../../../../.gitbook/assets/{144EBA57-05E7-4410-A8BE-47B13AEFB824}.png" alt=""><figcaption></figcaption></figure>

</details>

<details>

<summary>The /admin.php page uses a cookie that has been encoded multiple times. Try to decode the cookie until you get a value with 31-characters. Submit the value as the answer.</summary>

```bash
3dac93b8cd250aa8c1a36fffc79a17a
```

<figure><img src="../../../../../.gitbook/assets/{D3F2DFCD-CE5D-4751-85D2-ABBDD2CFC401}.png" alt=""><figcaption></figcaption></figure>

</details>

<details>

<summary>Once you decode the cookie, you will notice that it is only 31 characters long, which appears to be an md5 hash missing its last character. So, try to fuzz the last character of the decoded md5 cookie with all alpha-numeric characters, while encoding each request with the encoding methods you identified above. (You may use the "alphanum-case.txt" wordlist from Seclist for the payload)</summary>

```
HTB{burp_1n7rud3r_n1nj4!}
```

<figure><img src="../../../../../.gitbook/assets/{831D9C77-753E-4835-8AAB-969B581B772A}.png" alt=""><figcaption></figcaption></figure>

</details>

<details>

<summary>You are using the 'auxiliary/scanner/http/coldfusion_locale_traversal' tool within Metasploit, but it is not working properly for you. You decide to capture the request sent by Metasploit so you can manually verify it and repeat it. Once you capture the request, what is the 'XXXXX' directory being called in '/XXXXX/administrator/..'</summary>

```bash
msfconsole
use auxiliary/scanner/http/coldfusion_locale_traversal
set RHOSTS 154.57.164.83
set RPORT 32651
set PROXIES HTTP:127.0.0.1:8080
run
```

```bash
/CFIDE/administrator/index.cfm
```

* **CFIDE**

<figure><img src="../../../../../.gitbook/assets/{A0EFE890-6BCA-45C0-B0D9-9C0E425CD25F}.png" alt=""><figcaption></figcaption></figure>

</details>
