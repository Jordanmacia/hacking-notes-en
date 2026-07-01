---
description: >-
  XSS in a Literal Template with Escaped Unicode Characters notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: code
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---
# XSS in a Literal Template with Escaped Unicode Characters

### Reflected XSS Into a Template Literal with Angle Brackets, Single, Double Quotes, Backslash and Backticks Unicode-escaped

{% embed URL="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-JavaScript-template-literal-angle-brackets-single-double-quotes-backslash-backticks-escaped" %}

XSS reflected in a literal template (backticks) where `<` and `>` angle brackets as well as single and double quotes are encoded, and the backtick is escaped in Unicode. The objective: cause the execution of `alert()` within the string template.

The search parameter is reflected in a JavaScript literal template. The template string must be broken to run `alert()` from the reflected value.

<pre class="language-JavaScript"><code class="lang-JavaScript">var message = `2 search results for 'test'`;
<strong>document.getElementById('searchMessage').innerText = message;
</strong></code></pre>

<figure><img src="../../.gitbook/assets/image (416).png" alt=""><figcaption></figcaption></figure>

* The backtick character (`` ` ``) delimits the template literal; the page escapes the user-supplied backtick (for example, using Unicode escaping), preventing a simple breakout.

<figure><img src="../../.gitbook/assets/image (417).png" alt=""><figcaption></figcaption></figure>

Example of JS interpolation difference (illustration):

```javascript
variable = "Testing";
console.log("La variable est: ${variable}")
console.log(`La variable est: ${variable}`)
```

<figure><img src="../../.gitbook/assets/image (418).png" alt=""><figcaption></figcaption></figure>

The first line literally displays `${variable}`, the second interprets the variable with backticks.

* Trying to insert an interpolation expression that runs `alert()`:

```javascript
${alert(0)}
```

<figure><img src="../../.gitbook/assets/image (419).png" alt="" width="520"><figcaption></figcaption></figure>
