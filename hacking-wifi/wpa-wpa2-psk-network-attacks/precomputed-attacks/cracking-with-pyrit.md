---
description: Compare WPA/WPA2 password recovery speeds with Pyrit and Hashcat.
icon: key
---

# Cracking with Pyrit

This test compares password recovery performance with Pyrit and Hashcat. Each tool uses the same capture and password list.

The target password is `92212345`.

### Extract the hash

{% code overflow="wrap" %}
```bash
wpapcap2john Capture-01.cap > Hash
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (6) (1).png" alt=""><figcaption></figcaption></figure>

View the extracted hashes:

{% code overflow="wrap" %}
```bash
cat Hash
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (1) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Create the password list

Create a `passwords.txt` file with 100,000 candidates:

{% code overflow="wrap" %}
```bash
seq 92162345 92262345 > passwords.txt
```
{% endcode %}

### Test with John

Run the recovery:

{% code overflow="wrap" %}
```bash
john --format=wpapsk -w=passwords.txt Hash
```
{% endcode %}

This takes about 1 minute and 40 seconds.

<figure><img src="../../../.gitbook/assets/image (2) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Test with Pyrit

Next, identify the access point name. It is `Jordan`.

{% code overflow="wrap" %}
```bash
echo -n "$(cat hash.22000 | cut -d'*' -f6)" | xxd -r -p
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (3) (1) (1).png" alt=""><figcaption></figcaption></figure>

Pyrit uses `attack_passthrough` to calculate `PMK = PBKDF2(ESSID, password)` for every `passwords.txt` entry. It compares each result with the handshake.

{% code overflow="wrap" %}
```bash
pyrit -r Capture-01.cap -e Jordan -i passwords.txt attack_passthrough
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (5) (1) (1).png" alt=""><figcaption></figcaption></figure>

This takes 1 min 29 seconds.

### Compare with Hashcat

The equivalent Hashcat workflow begins by converting the capture:

```bash
hcxpcapngtool -o hash.22000 Capture-01.cap
```

Then run the recovery:

{% code overflow="wrap" %}
```bash
hashcat -m 22000 hash.22000 passwords.txt
```
{% endcode %}

This takes about 1 minute and 30 seconds.

<figure><img src="../../../.gitbook/assets/image (4) (1) (1).png" alt=""><figcaption></figcaption></figure>
