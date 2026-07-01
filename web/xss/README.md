---
description: >-
  Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass, AngularJS sandbox escape, cookie theft, and credential capture.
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
# XSS

XSS notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Cross-site scripting, reflected XSS, stored XSS, DOM XSS, CSP bypass, AngularJS sandbox escape, cookie theft, and credential capture.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="capture-de-mots-de-passe-via-xss.md">Password Capture via XSS</a></td></tr><tr><td><a href="evasion-du-sandbox-angularjs-avec-csp.md">AngularJS Sandbox Escape with CSP</a></td></tr><tr><td><a href="evasion-du-sandbox-angularjs-sans-chaines.md">AngularJS Sandbox Escape without Strings</a></td></tr><tr><td><a href="vol-de-cookies-via-xss.md">Cookie Theft via XSS</a></td></tr><tr><td><a href="xss-dom-document.write-avec-location.search.md">XSS DOM document.write with location.search</a></td></tr><tr><td><a href="xss-dom-dans-angularjs-chevrons-et-guillemets-encodes.md">DOM XSS in AngularJS with Encoded Angle Brackets and Quotes</a></td></tr><tr><td><a href="xss-dom-dans-lattribut-href-avec-jquery-et-location.search.md">DOM XSS in an href Attribute with jQuery and location.search</a></td></tr><tr><td><a href="xss-dom-reflechi.md">XSS DOM Reflected</a></td></tr><tr><td><a href="xss-dom-stocke.md">XSS DOM Stored</a></td></tr><tr><td><a href="xss-dom-avec-document.write-a-linterieur-dun-select.md">XSS DOM with document.write Inside a Select</a></td></tr><tr><td><a href="xss-dom-avec-innerhtml-et-location.search.md">DOM XSS with innerHTML and location.search</a></td></tr><tr><td><a href="xss-dom-avec-jquery-et-evenement-hashchange.md">DOM XSS with jQuery and hashchange</a></td></tr><tr><td><a href="xss-dans-un-template-literal-avec-caracteres-unicode-echappes.md">XSS in a Literal Template with Escaped Unicode Characters</a></td></tr><tr><td><a href="xss-dans-une-chaine-javascript-avec-apostrophe-et-antislash-echappes.md">XSS in a JavaScript String with Apostrophe and Backslash Escaped</a></td></tr><tr><td><a href="xss-dans-une-chaine-js-chevrons-encodes-guillemets-doubles-encodes-et-apostrophe-echappee.md">XSS in a JavaScript String with Encoded Angle Brackets, Encoded Double Quotes, and Escaped Apostrophe</a></td></tr><tr><td><a href="xss-dans-une-url-javascript-avec-caracteres-limites.md">XSS in a JavaScript URL with Limited Characters</a></td></tr><tr><td><a href="xss-reflechi-dans-du-html-sans-encodage.md">XSS Reflected in HTML without Encoding</a></td></tr><tr><td><a href="xss-reflechi-dans-la-balise-canonical.md">XSS Reflected in the Canonical Tag</a></td></tr><tr><td><a href="xss-reflechi-dans-le-html-avec-balises-bloquees.md">XSS Reflected in HTML with Blocked Tags</a></td></tr><tr><td><a href="xss-reflechi-dans-un-attribut-avec-les-chevrons-encodes.md">XSS Reflected in an Attribute with Encoded Angle Brackets</a></td></tr><tr><td><a href="xss-reflechi-dans-une-chaine-javascript-chevrons-html-encodes.md">Reflected XSS in a JavaScript String with HTML-Encoded Angle Brackets</a></td></tr><tr><td><a href="xss-reflechi-protege-par-une-csp-tres-stricte-attaque-par-balisage-suspendu.md">Reflected XSS Protected by a Very Strict CSP Attack by Dangling Markup</a></td></tr><tr><td><a href="xss-reflechi-balises-svg-autorisees.md">Reflected XSS with Allowed SVG Tags</a></td></tr><tr><td><a href="xss-reflechi-avec-seulement-des-balises-personnalisees.md">XSS Reflected with Only Custom Tags</a></td></tr><tr><td><a href="xss-stocke-contexte-html-sans-encodage.md">Stored XSS in HTML Context without Encoding</a></td></tr><tr><td><a href="xss-stocke-dans-href-dune-ancre-avec-guillemets-encodes.md">Stored XSS in an Anchor href with Encoded Quotes</a></td></tr><tr><td><a href="xss-stocke-dans-onclick-avec-encodage-complet.md">Stored XSS in onclick with Full Encoding</a></td></tr><tr><td><a href="xss-pour-contourner-les-defenses-csrf.md">XSS to Bypass CSRF Defenses</a></td></tr><tr><td><a href="xss-avec-csp-et-technique-de-contournement.md">XSS with CSP and Bypass Technique</a></td></tr><tr><td><a href="xss-avec-evenements-et-attributs-href-bloques.md">XSS with Blocked Events and href Attributes</a></td></tr></tbody></table>
