---
title: EL Injection
description: >-
  Jakarta EL and Spring SpEL probes for expression evaluation, context variables, method access, and parser-specific delimiters.
icon: bolt
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# EL Injection

## EL Injection — Jakarta EL & Spring Expressions

{% hint style="info" %}
**What is EL Injection?**

Expression Language injection occurs when input is evaluated as an expression rather than treated as plain text. Jakarta EL and Spring Expression Language (SpEL) are distinct languages. Delimiters can be supplied by a framework or template parser, while a direct expression evaluator may expect only the expression body.
{% endhint %}

<details open>

<summary>Jakarta EL Evaluation</summary>

Jakarta EL commonly uses ${...} for immediate expressions and #{...} for deferred expressions. The embedding framework determines whether either delimiter is parsed.

{% code title="Immediate arithmetic marker" overflow="wrap" %}
```text
${6 * 8}
```
{% endcode %}

{% code title="Deferred arithmetic marker" overflow="wrap" %}
```text
#{6 * 8}
```
{% endcode %}

{% code title="String method invocation" overflow="wrap" %}
```text
${'el_marker'.toUpperCase()}
```
{% endcode %}

Requires a method-capable EL version and a resolver allowing the invocation.

{% code title="Conditional result marker" overflow="wrap" %}
```text
${1 == 1 ? 'EL_TRUE' : 'EL_FALSE'}
```
{% endcode %}

{% code title="Expression embedded in surrounding text" overflow="wrap" %}
```text
prefix-${6 * 8}-suffix
```
{% endcode %}

A composite expression is meaningful only in a context that parses template text.

</details>

<details open>

<summary>Context Objects</summary>

These names are examples of application-provided objects. They are not universal EL globals.

{% code title="Read a known bean property" overflow="wrap" %}
```text
${probeBean.label}
```
{% endcode %}

{% code title="Resolve a map key" overflow="wrap" %}
```text
${probeMap['marker']}
```
{% endcode %}

{% code title="Null or empty check" overflow="wrap" %}
```text
${empty probeBean}
```
{% endcode %}

The empty operator is part of Jakarta EL; its result does not establish arbitrary class access.

{% code title="JSP request parameter lookup" overflow="wrap" %}
```text
${param.probe}
```
{% endcode %}

param is a JSP implicit object, not a generic Jakarta EL variable.

</details>

<details open>

<summary>SpEL Expression Bodies</summary>

A direct SpEL parser accepts expression bodies. #{} wrapping is commonly used by Spring configuration or a configured template parser.

{% code title="Direct SpEL arithmetic body" overflow="wrap" %}
```text
6 * 8
```
{% endcode %}

{% code title="Spring template-style expression" overflow="wrap" %}
```text
#{6 * 8}
```
{% endcode %}

{% code title="SpEL string transformation" overflow="wrap" %}
```text
'spel_marker'.toUpperCase()
```
{% endcode %}

{% code title="SpEL named variable" overflow="wrap" %}
```text
#probe
```
{% endcode %}

Requires the application to have registered probe in its evaluation context.

{% code title="SpEL static type reference" overflow="wrap" %}
```text
T(java.lang.Math).abs(-48)
```
{% endcode %}

Type references depend on the evaluation context; restricted contexts can reject them.

{% code title="SpEL system-property lookup" overflow="wrap" %}
```text
T(java.lang.System).getProperty('java.version')
```
{% endcode %}

Use only after confirming SpEL and allowed type/method access. Jakarta EL does not use SpEL's T(...) type syntax.

</details>

