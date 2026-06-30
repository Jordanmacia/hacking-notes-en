---
icon: shield-halved
noIndex: true
---


# SSI Injection

## Introduction to SSI Injection

Server-Side Includes (SSI) is a technology that web applications use to create dynamic content on HTML pages. SSI is supported by many popular web servers such as [Apache](https://httpd.apache.org/docs/current/howto/ssi.html) and [IIS](https://learn.microsoft.com/en-us/iis/configuration/system.webserver/serversideinclude). The use of SSI can often be inferred from the file extension. Typical file extensions include `.shtml`, `.shtm`, and `.stm`. However, web servers can be configured to support SSI directives in arbitrary file extensions. As such, we cannot conclusively determine whether SSI is used solely based on the file extension.

### SSI Directives

SSI utilizes `directives` to add dynamically generated content to a static HTML page. These directives consist of the following components:

* `name`: the directive's name
* `parameter name`: one or more parameters
* `value`: one or more parameter values

An SSI directive has the following syntax:

Code: ssi

```ssi
<!--#name param1="value1" param2="value" -->
```

For instance, the following are some common SSI directives.

**printenv**

This directive prints environment variables. It does not take any variables.

Code: ssi

```ssi
<!--#printenv -->
```

**config**

This directive changes the SSI configuration by specifying corresponding parameters. For instance, it can be used to change the error message using the `errmsg` parameter:

Code: ssi

```ssi
<!--#config errmsg="Error!" -->
```

**echo**

This directive prints the value of any variable given in the `var` parameter. Multiple variables can be printed by specifying multiple `var` parameters. For instance, the following variables are supported:

* `DOCUMENT_NAME`: the current file's name
* `DOCUMENT_URI`: the current file's URI
* `LAST_MODIFIED`: timestamp of the last modification of the current file
* `DATE_LOCAL`: local server time

Code: ssi

```ssi
<!--#echo var="DOCUMENT_NAME" var="DATE_LOCAL" -->
```

**exec**

This directive executes the command given in the `cmd` parameter:

Code: ssi

```ssi
<!--#exec cmd="whoami" -->
```

**include**

This directive includes the file specified in the `virtual` parameter. It only allows for the inclusion of files in the web root directory.

Code: ssi

```ssi
<!--#include virtual="index.html" -->
```

### SSI Injection

SSI injection occurs when an attacker can inject SSI directives into a file that is subsequently served by the web server, resulting in the execution of the injected SSI directives. This scenario can occur in a variety of circumstances. For instance, when the web application contains a vulnerable file upload vulnerability that enables an attacker to upload a file containing malicious SSI directives into the web root directory. Additionally, attackers might be able to inject SSI directives if a web application writes user input to a file in the web root directory.

<details>

<summary>Exploit the SSI Injection vulnerability to obtain RCE and read the flag.</summary>

{% code overflow="wrap" %}
```shellscript
<!--#exec cmd="cat /flag.txt" -->
```
{% endcode %}

* HTB{81e5d8e80eec8e961a31229e4a5e737e}

</details>

## Preventing SSI Injection

As we have seen, improper implementation of SSI can result in web vulnerabilities. SSI injection can result in devastating consequences, including remote code execution and, thus, takeover of the web server. To prevent SSI injection, a web application using SSI must implement appropriate security measures.

### Prevention

As with any injection vulnerability, developers must carefully validate and sanitize user input to prevent SSI injection. This is particularly important when user input is used within SSI directives or written to files that may contain SSI directives according to the web server configuration. Additionally, it is vital to configure the web server to restrict the use of SSI to particular file extensions and potentially even particular directories. Additionally, the capabilities of specific SSI directives can be limited to mitigate the impact of SSI injection vulnerabilities. For instance, it may be possible to disable the `exec` directive if it is not actively required.
