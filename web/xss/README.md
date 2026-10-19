---
description: >-
  Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass,
  AngularJS sandbox escape, cookie theft, and credential capture.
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - cross-site-scripting
  - reflected-xss
  - stored-xss
  - dom-xss
  - csp-bypass
  - angularjs-sandbox-escape
  - cookie-theft
  - and-credential-capture
---

# Cross-Site Scripting (XSS)

XSS notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="angularjs-sandbox-escape-with-csp.md">angularjs-sandbox-escape-with-csp.md</a></td></tr><tr><td><a href="angularjs-sandbox-escape-without-strings.md">angularjs-sandbox-escape-without-strings.md</a></td></tr><tr><td><a href="cookie-theft-via-xss.md">cookie-theft-via-xss.md</a></td></tr><tr><td><a href="dom-xss-in-href-attribute-with-jquery-location-search.md">dom-xss-in-href-attribute-with-jquery-location-search.md</a></td></tr><tr><td><a href="dom-xss-in-angularjs-with-encoded-angle-brackets-and-quotes.md">dom-xss-in-angularjs-with-encoded-angle-brackets-and-quotes.md</a></td></tr><tr><td><a href="dom-xss-with-innerhtml-and-location-search.md">dom-xss-with-innerhtml-and-location-search.md</a></td></tr><tr><td><a href="dom-xss-with-jquery-hashchange-event.md">dom-xss-with-jquery-hashchange-event.md</a></td></tr><tr><td><a href="password-capture-via-xss.md">password-capture-via-xss.md</a></td></tr><tr><td><a href="reflected-xss-in-a-javascript-string-with-html-encoded-angle-brackets.md">reflected-xss-in-a-javascript-string-with-html-encoded-angle-brackets.md</a></td></tr><tr><td><a href="reflected-xss-protected-by-strict-csp-with-dangling-markup.md">reflected-xss-protected-by-strict-csp-with-dangling-markup.md</a></td></tr><tr><td><a href="reflected-xss-with-svg-tags-allowed.md">reflected-xss-with-svg-tags-allowed.md</a></td></tr><tr><td><a href="stored-xss-in-anchor-href-with-encoded-quotes.md">stored-xss-in-anchor-href-with-encoded-quotes.md</a></td></tr><tr><td><a href="stored-xss-in-html-context-without-encoding.md">stored-xss-in-html-context-without-encoding.md</a></td></tr><tr><td><a href="stored-xss-in-onclick-with-full-encoding.md">stored-xss-in-onclick-with-full-encoding.md</a></td></tr><tr><td><a href="dom-xss-document-write-with-location-search.md">dom-xss-document-write-with-location-search.md</a></td></tr><tr><td><a href="reflected-dom-xss.md">reflected-dom-xss.md</a></td></tr><tr><td><a href="stored-dom-xss.md">stored-dom-xss.md</a></td></tr><tr><td><a href="xss-dom-with-document-write-inside-a-select.md">xss-dom-with-document-write-inside-a-select.md</a></td></tr><tr><td><a href="xss-in-a-javascript-string-with-apostrophe-and-backslash-escaped.md">xss-in-a-javascript-string-with-apostrophe-and-backslash-escaped.md</a></td></tr><tr><td><a href="xss-in-a-javascript-string-with-encoded-angle-brackets-encoded-double-quotes-and-escaped-apostrophe.md">xss-in-a-javascript-string-with-encoded-angle-brackets-encoded-double-quotes-and-escaped-apostrophe.md</a></td></tr><tr><td><a href="xss-in-javascript-url-with-limited-characters.md">xss-in-javascript-url-with-limited-characters.md</a></td></tr><tr><td><a href="xss-in-template-literal-with-escaped-unicode.md">xss-in-template-literal-with-escaped-unicode.md</a></td></tr><tr><td><a href="xss-reflected-in-an-attribute-with-encoded-angle-brackets.md">xss-reflected-in-an-attribute-with-encoded-angle-brackets.md</a></td></tr><tr><td><a href="reflected-xss-in-html-with-blocked-tags.md">reflected-xss-in-html-with-blocked-tags.md</a></td></tr><tr><td><a href="reflected-xss-in-html-without-encoding.md">reflected-xss-in-html-without-encoding.md</a></td></tr><tr><td><a href="reflected-xss-in-canonical-link-tag.md">reflected-xss-in-canonical-link-tag.md</a></td></tr><tr><td><a href="reflected-xss-with-custom-tags-only.md">reflected-xss-with-custom-tags-only.md</a></td></tr><tr><td><a href="xss-to-bypass-csrf-defenses.md">xss-to-bypass-csrf-defenses.md</a></td></tr><tr><td><a href="xss-with-blocked-events-and-href-attributes.md">xss-with-blocked-events-and-href-attributes.md</a></td></tr><tr><td><a href="xss-with-csp-bypass.md">xss-with-csp-bypass.md</a></td></tr></tbody></table>
