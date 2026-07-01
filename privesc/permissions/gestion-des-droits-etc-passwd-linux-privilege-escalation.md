---
icon: shield-halved
---

# Permission Management (/etc/passwd) - Linux Privilege Escalation

If we filter the files with the ** writeability** of the system, then the  /etc/passwd 

```bash
find / -writable 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231125003224.png" alt=""><figcaption></figcaption></figure>

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002628.png" alt=""><figcaption></figcaption></figure></div>

With **openssl**, if we create a password, it returns it to SSL format

```bash
openssl passwd
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231125002939.png" alt=""><figcaption></figcaption></figure></div>

We paste this string on the root user and the system will read it from /etc/passwd before /etc/shadow:

<figure><img src="../../.gitbook/assets/Pasted image 20231125003422.png" alt=""><figcaption></figcaption></figure>
