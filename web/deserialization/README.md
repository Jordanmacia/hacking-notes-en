---
title: "PortSwigger Deserialization Labs: Objects and Gadget Chains"
description: >-
  Insecure deserialization, serialized object tampering, gadget chains, PHAR,
  Java, PHP, Ruby, and object injection.
icon: box-open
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
  - insecure-deserialization
  - serialized-object-tampering
  - gadget-chains
  - phar
  - java
  - php
  - ruby
  - and-object-injection
---

# PortSwigger Deserialization Labs: Objects and Gadget Chains

Deserialization notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Changing Serialized Data Types</h4></td><td>Changing Serialized Data Types notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="changing-serialized-data-types.md">changing-serialized-data-types.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Custom String for a PHP Deserialization Gadget Chain</h4></td><td>Custom String for a PHP Deserialization Gadget Chain notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="custom-chain-for-php-deserialization-gadget-chain.md">custom-chain-for-php-deserialization-gadget-chain.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Custom String for PHP Deserialization Gadget Chain</h4></td><td>Custom String for Php Deserialization Gadget Chain notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="custom-string-for-php-deserialization-gadget-chain.md">custom-string-for-php-deserialization-gadget-chain.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Developing a Custom Gadget Chain for Java Deserialization</h4></td><td>Developing a Custom Gadget Chain for Java Deserialization notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation cont</td><td><a href="developing-custom-gadget-chain-for-java-deserialization.md">developing-custom-gadget-chain-for-java-deserialization.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Editing Serialized Objects</h4></td><td>Editing Serialized Objects notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="editing-serialized-objects.md">editing-serialized-objects.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Exploitation via Application Functionality</h4></td><td>Exploitation via Application Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="exploiting-application-functionality.md">exploiting-application-functionality.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Exploiting Application Functionality</h4></td><td>Exploiting Application Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="operation-via-application-functionalities.md">operation-via-application-functionalities.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Injecting Arbitrary Objects in PHP</h4></td><td>Injecting Arbitrary Objects in PHP notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="injecting-arbitrary-objects-in-php.md">injecting-arbitrary-objects-in-php.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Java Deserialization with Apache Commons</h4></td><td>Java Deserialization with Apache Commons notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="java-deserialization-with-apache-commons.md">java-deserialization-with-apache-commons.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>PHAR Deserialization with Customized Chain</h4></td><td>PHAR Deserialization with Customized Chain notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="phar-deserialization-with-custom-chain.md">phar-deserialization-with-custom-chain.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>PHP Deserialization with a Prebuilt Gadget Chain</h4></td><td>PHP Deserialization with a Prebuilt Gadget Chain notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="php-deserialization-with-prebuilt-gadget-chain.md">php-deserialization-with-prebuilt-gadget-chain.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Ruby Deserialization with a Documented Gadget</h4></td><td>Ruby Deserialization with a Documented Gadget notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="ruby-deserialization-with-documented-gadget-chain.md">ruby-deserialization-with-documented-gadget-chain.md</a></td></tr><tr><td><h3><i class="fa-box-open" style="color:$warning;">:box-open:</i></h3></td><td><h4>Ruby Deserialization with Documented Gadget</h4></td><td>Ruby Deserialization with Documented Gadget notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="ruby-deserialization-with-documented-gadget.md">ruby-deserialization-with-documented-gadget.md</a></td></tr></tbody></table>
