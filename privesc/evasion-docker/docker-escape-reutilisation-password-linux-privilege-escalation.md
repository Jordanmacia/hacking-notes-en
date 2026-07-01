---
icon: docker
---

# Docker Escape (Password Reuse) - Linux Privilege Escalation

Docker escape:

We observe that the IP address is not that of the machine (IP machine: 10.10.11.130; IP container Docker: 172.19.0.2).

<div data-full-width="true"><figure><img src="../../.gitbook/assets/image (1298).png" alt=""><figcaption></figcaption></figure></div>

We will scan the ports manually, since `nmap` is not installed on the gateway (172.19.0.1) :

```bash
for PORT in {0..1000}; do timeout 1 bash -c "</dev/tcp/172.19.0.1/$PORT
&>/dev/null" 2>/dev/null && echo "port $PORT is open"; done
```

We observe that port 22 is open (internal), so we can connect via SSH.

```bash
for PORT in {0..1000}; do timeout 1 bash -c "</dev/tcp/172.19.0.1/$PORT&>/dev/null" 2>/dev/null && echo "port $PORT is open"; done
```

<figure><img src="../../.gitbook/assets/image (1299).png" alt=""><figcaption></figcaption></figure>

If we try to log in with the root account using the `superadministrator` password, we cannot log in, but with `augustus`, we manage to get a shell.

<figure><img src="../../.gitbook/assets/image (1300).png" alt=""><figcaption></figcaption></figure>
