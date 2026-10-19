---
title: "PortSwigger Access Control Labs: IDOR and Authorization Bypasses"
description: >-
  Broken access control, IDOR, privilege escalation, role manipulation,
  authorization bypass, and admin panel exposure.
icon: user-lock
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
  - broken-access-control
  - idor
  - privilege-escalation
  - role-manipulation
  - authorization-bypass
  - and-admin-panel-exposure
---

# PortSwigger Access Control Labs: IDOR and Authorization Bypasses

Access Control notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Access Control Based on the Referer Header</h4></td><td>Access Control Based on the Referer Header notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="access-control-based-on-the-referer-header.md">access-control-based-on-the-referer-header.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Admin Functionality with Unpredictable URL</h4></td><td>Admin Functionality with Unpredictable URL notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="admin-functionality-with-unpredictable-url.md">admin-functionality-with-unpredictable-url.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Bypassing Access Control Based on HTTP Method</h4></td><td>Bypassing Access Control Based on HTTP Method notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="bypassing-access-control-based-on-http-method.md">bypassing-access-control-based-on-http-method.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Bypassing URL Based Access Control</h4></td><td>Bypassing URL Based Access Control notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="bypassing-url-based-access-control.md">bypassing-url-based-access-control.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Change Role in User Profile</h4></td><td>Change Role in User Profile notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="change-role-in-user-profile.md">change-role-in-user-profile.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Changing the Role in the User Profile</h4></td><td>Changing the Role in the User Profile notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="changing-the-role-in-the-user-profile.md">changing-the-role-in-the-user-profile.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Data Filtering During Redirection with Parameter Controlled Id</h4></td><td>Data Filtering During Redirection with Parameter Controlled Id notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation</td><td><a href="data-filtering-during-redirection-with-parameter-controlled-id.md">data-filtering-during-redirection-with-parameter-controlled-id.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Insecure Direct References to Objects</h4></td><td>Insecure Direct References to Objects notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="insecure-direct-references-to-objects.md">insecure-direct-references-to-objects.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Multi Step Process without Access Control</h4></td><td>Multi Step Process without Access Control notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="multi-step-process-without-access-control.md">multi-step-process-without-access-control.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Password Filtering via Parameter Controlled Id</h4></td><td>Password Filtering via Parameter Controlled Id notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="password-filtering-via-parameter-controlled-id.md">password-filtering-via-parameter-controlled-id.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>Unprotected Admin Functionality</h4></td><td>Unprotected Admin Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="unprotected-admin-functionality.md">unprotected-admin-functionality.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>User Id Controlled by Parameter</h4></td><td>User Id Controlled by Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="user-id-controlled-by-parameter.md">user-id-controlled-by-parameter.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>User Id Controlled by Parameter Unpredictable Guid</h4></td><td>User Id Controlled by Parameter Unpredictable Guid notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="user-id-controlled-by-parameter-unpredictable-guid.md">user-id-controlled-by-parameter-unpredictable-guid.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>User ID Controlled by Unpredictable GUID Parameter</h4></td><td>User ID Controlled by Unpredictable GUID Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="user-id-controlled-by-unpredictable-guid-parameter.md">user-id-controlled-by-unpredictable-guid-parameter.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$warning;">:user-lock:</i></h3></td><td><h4>User Role Controlled by a Parameter</h4></td><td>User Role Controlled by a Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="user-role-controlled-by-a-parameter.md">user-role-controlled-by-a-parameter.md</a></td></tr></tbody></table>
