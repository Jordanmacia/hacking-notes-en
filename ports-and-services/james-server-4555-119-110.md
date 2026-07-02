---
icon: envelope
description: Apache James enumeration across NNTP, remote administration, POP3 mailbox access, password reset abuse, and credential discovery.
layout:
  description:
    visible: false
---

# James Server - 4555/119/110

### Port 119 - NNTP

> Port 119 uses the Network News Transfer Protocol (NNTP) service. The server runs an instance of Apache James, a mail and news server. Connect with `netcat`, but no relevant information is found.

```bash
nc 10.10.10.51 119
```

<figure><img src="../.gitbook/assets/image (2585).png" alt=""><figcaption></figcaption></figure>

### Port 4555 - Remote Administration Tool

> In the context of remote administration, it can be exploited to access control panels or to interact with remote services on the target machine. It is important to scan it to check if it is open and which service it is hosting.

Connect to the James administration panel via Telnet:

```bash
telnet 10.10.10.51 4555
```

<figure><img src="../.gitbook/assets/image (2582).png" alt=""><figcaption></figcaption></figure>

Default credentials are found:

* **Username** : root
* **Password** : root

<figure><img src="../.gitbook/assets/image (2583).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2584).png" alt=""><figcaption></figcaption></figure>

After logging in, the James admin panel allows user enumeration with the `listusers` command. Five users are discovered:

* `user: james`
* `user: thomas`
* `user: john`
* `user: mindy`
* `user: mailadmin`

<figure><img src="../.gitbook/assets/image (2586).png" alt=""><figcaption></figcaption></figure>

The `setpassword` command can change user passwords so the mailboxes can be accessed over POP3 on port 110. Change the password for each user:

```ada
setpassword james james
setpassword thomas thomas
setpassword john john
setpassword mindy mindy
setpassword mailadmin mailadmin
```

<figure><img src="../.gitbook/assets/image (2587).png" alt=""><figcaption></figcaption></figure>

### Port 110 - POP3

> Port 110 is the standard port used for **POP3** (Post Office Protocol version 3). Email clients use this protocol to retrieve messages from a server.

Connect to the POP3 service via Telnet:

<pre class="language-bash"><code class="lang-bash"><strong>telnet 10.10.10.51 110
</strong></code></pre>

Log in with the following commands:

```ada
USER <user>
PASS <password>
```

List the messages with the `list` command.

There are no messages in the `james` and `thomas` mailboxes.

<figure><img src="../.gitbook/assets/image (2588).png" alt=""><figcaption></figcaption></figure>

However, the `john` mailbox has a message that can be retrieved with `retr 1`. The message contains the following text:

> John,
>
> Can you restrict Mindy's access until she is allowed to join the program? Also make sure to send her a temporary password so she can log into her accounts.
>
> Thanks in advance.
>
> Regards,/
> James

<figure><img src="../.gitbook/assets/image (2589).png" alt=""><figcaption></figcaption></figure>

This suggests that the `mindy` user has credentials in the mailbox. The following information is found:

* **Username** : mindy
* **Password** : P@55W0rd1!2@

<div data-full-width="true"><figure><img src="../.gitbook/assets/image (2590).png" alt=""><figcaption></figcaption></figure></div>
