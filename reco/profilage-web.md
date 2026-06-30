---
description: >-
  Web profiling techniques for identifying technologies, frameworks, CMS,
  servers, libraries, and exposed versions on a target website.
icon: fingerprint
---

# Web Profiling

Web profiling identifies the target technology stack, including CMS, frameworks, web servers, JavaScript libraries, analytics tools, security products, and exposed versions.

{% hint style="info" %}
There are many ways to learn about the technologies used by a website. Thanks to different tools accessible from the console, browser extensions or specialized sites, you can obtain detailed information on the technologies used by a page. Here are several methods to identify them:
{% endhint %}

## WhatWeb:

> WhatWeb is a very popular command line tool for identifying the technologies used by a website. Fast and accurate, it can detect a wide range of technologies, including CMS, frameworks, web servers, analytics tools, etc. What sets it apart is its ability to analyze HTTP headers, source code, and other elements on the page.

```bash
whatweb https://website.com
```

This command will provide you with a detailed overview of the technologies used by the site, including the CMS, JavaScript libraries, analytics tools, and much more.

<figure><img src="../.gitbook/assets/image (1083).png" alt=""><figcaption></figcaption></figure>

## BuiltWith:

> [BuiltWith](https://builtwith.com) is one of the most detailed tools for analyzing website technologies. This online service offers a comprehensive view of the technologies used, such as servers, frameworks, libraries, marketing and security tools, and even versions of certain technologies. Although the information provided can sometimes be excessive, this tool is still great for getting a complete view.

<figure><img src="../.gitbook/assets/{C791C4A5-25E0-42EC-877D-1C68EF98D1C9}.png" alt=""><figcaption></figcaption></figure>

## Wappalyzer:

> [Wappalyzer ](https://www.wappalyzer.com/) is a browser extension that stands out for its simplicity and efficiency. As soon as you access a website, the extension automatically detects the technologies used, including CMS, web servers, JavaScript libraries, and more. One of Wappalyzer's strengths lies in its speed, particularly in providing essential information instantly. Additionally, it can sometimes display the versions of detected technologies.

<figure><img src="../.gitbook/assets/{8EB1F383-5F8F-4264-A525-B2532475C9EC}.png" alt=""><figcaption></figcaption></figure>
