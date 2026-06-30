---
icon: key
noIndex: true
---


# Authentication Bypasses

## Authentication Bypass via Direct Access

After discussing various attacks on flawed authentication implementations, this section will highlight vulnerabilities that enable the complete bypass of authentication mechanisms.

### Direct Access

The most straightforward way of bypassing authentication checks is to request the protected resource directly from an unauthenticated context. An unauthenticated attacker can access protected information if the web application does not properly verify that the request is authenticated.

For instance, let us assume that we know that the web application redirects users to the `/admin.php` endpoint after successful authentication, providing protected information only to authenticated users. If the web application relies solely on the login page to authenticate users, we can access the protected resource directly by accessing the `/admin.php` endpoint.

While this scenario is uncommon in the real world, a slight variant occasionally happens in vulnerable web applications. To illustrate the vulnerability, let us assume a web application uses the following snippet of PHP code to verify whether a user is authenticated:

Code: php

```php
if(!$_SESSION['active']) {
	header("Location: index.php");
}
```

This code redirects the user to `/index.php` if the session is not active, i.e., if the user is not authenticated. However, the PHP script does not stop execution, resulting in protected information within the page being sent in the response body:

![HTTP request and response. Request: GET /admin.php. Response: 302 Found, redirects to index.php. Includes HTML head with links to stylesheets and Google Fonts.](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_directaccess_1.png)

As we can see, the entire admin page is contained in the response body. However, if we attempt to access the page in our web browser, the browser follows the redirect and displays the login prompt instead of the protected admin page. We can easily trick the browser into displaying the admin page by intercepting the response and changing the status code from `302` to `200`. To do this, enable `Intercept` in Burp. Afterward, browse to the `/admin.php` endpoint in the web browser. Next, right-click on the request and select `Do intercept > Response to this request` to intercept the response:

![HTTP request to /admin.php on 172.17.0.2. Intercept is on. Context menu options include sending to various tools, changing request method, and copying URL. Inspector shows request details.](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_directaccess_2_2.png)

Afterward, forward the request by clicking on `Forward`. Since we intercepted the response, we can now edit it. To force the browser to display the content, we need to change the status code from `302 Found` to `200 OK`:

![HTTP response from /admin.php on 172.17.0.2. Status: 200 OK. Server: Apache/2.4.59 (Debian). Content-Type: text/html; charset=UTF-8. Content-Length: 14465. Intercept is on.](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_directaccess_3.png)

Afterward, we can forward the response. If we switch back to our browser window, we can see that the protected information is rendered:

<figure><img src="https://academy.hackthebox.com/storage/modules/269/bypass/bypass_directaccess_4.png" alt=""><figcaption></figcaption></figure>

To prevent the protected information from being returned in the body of the redirect response, the PHP script needs to exit after issuing the redirect:

```php
if(!$_SESSION['active']) {
	header("Location: index.php");
	exit;
}
```

<details>

<summary>Apply what you learned in this section to bypass authentication to obtain the flag.</summary>

{% code overflow="wrap" %}
```bash
Do intercept > Response to this request
```
{% endcode %}

* HTB{913ab2d84b8db21854c696dee1f1db68}

</details>

## Authentication Bypass via Parameter Modification

An authentication implementation can be flawed if it depends on the presence or value of an HTTP parameter, introducing authentication vulnerabilities. As in the previous section, such vulnerabilities might lead to authentication and authorization bypasses, allowing for privilege escalation.

This type of vulnerability is closely related to authorization issues such as `Insecure Direct Object Reference (IDOR)` vulnerabilities, which are covered in more detail in the [Web Attacks](https://enterprise.hackthebox.com/academy-lab/28941/preview/modules/134) module.

### Parameter Modification

Let us take a look at our target web application. This time, we are provided with credentials for the user `htb-stdnt`. After logging in, we are redirected to `/admin.php?user_id=183`:

![HTTP request and response. Request: POST to /index.php with username "htb-stdnt" and password "AcademyStudent%21". Response: 302 Found, redirects to /admin.php?user\_id=183. Server: Apache/2.4.59 (Debian).](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_param_1.png)

In our web browser, we can see that we seem to be lacking privileges, as we can only see a part of the available data:

<figure><img src="https://academy.hackthebox.com/storage/modules/269/bypass/bypass_param_2.png" alt=""><figcaption></figcaption></figure>

To investigate the purpose of the `user_id` parameter, let us remove it from our request to `/admin.php`. When doing so, we are redirected back to the login screen at `/index.php`, even though our session provided in the `PHPSESSID` cookie is still valid:

![HTTP request and response. Request: GET /admin.php with PHPSESSID cookie. Response: 302 Found, redirects to index.php. Server: Apache/2.4.59 (Debian).](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_param_3.png)

Thus, we can assume that the parameter `user_id` is related to authentication. We can bypass authentication entirely by accessing the URL `/admin.php?user_id=183` directly:

![HTTP request and response. Request: GET /admin.php?user\_id=183. Response: 200 OK. Server: Apache/2.4.59 (Debian). Content-Type: text/html; charset=UTF-8.](https://academy.hackthebox.com/storage/modules/269/bypass/bypass_param_4.png)

Based on the parameter name `user_id`, we can infer that the parameter specifies the ID of the user accessing the page. If we can guess or brute-force the user ID of an administrator, we might be able to access the page with administrative privileges, thus revealing the admin information. We can use the techniques discussed in the `Brute-Force Attacks` sections to obtain an administrator ID. Afterward, we can obtain administrative privileges by specifying the admin's user ID in the `user_id` parameter.

### Final Remark

Note that many more advanced vulnerabilities can also lead to an authentication bypass, which we have not covered in this module but are covered by more advanced modules. For instance, type juggling leading to an authentication bypass is covered in the [Whitebox Attacks](https://enterprise.hackthebox.com/academy-lab/28941/preview/modules/205) module, how different injection vulnerabilities can lead to an authentication bypass is covered in the [Injection Attacks](https://enterprise.hackthebox.com/academy-lab/28941/preview/modules/204) and [SQL Injection Fundamentals](https://enterprise.hackthebox.com/academy-lab/28941/preview/modules/33) modules, and logic bugs that can lead to an authentication bypass are covered in the [Parameter Logic Bugs](https://enterprise.hackthebox.com/academy-lab/28941/preview/modules/239) module.

<details>

<summary>Apply what you learned in this section to bypass authentication to obtain the flag.</summary>

{% code overflow="wrap" %}
```bash
ffuf -w user_id.txt -X GET -b 'PHPSESSID=br7f5u19vsee3kcs4n8teiq3mo' -u 'http://154.57.164.64:30820/admin.php?user_id=FUZZ' -fr 'Could not load admin data'
```
{% endcode %}

* 372

HTB{63593317426484ea6d270c2159335780}

</details>
