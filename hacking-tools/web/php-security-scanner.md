---
description: >-
  PHP Security Scanner notes for dangerous function analysis, static review
  rules, source-to-sink triage, configuration hardening, and privilege escalation
  risk mapping in authorized PHP assessments.
icon: shield-halved
tags:
  - php
  - security-scanner
  - static-analysis
  - sast
  - pentesting
  - code-review
  - privilege-escalation
  - premium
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
---

# PHP Security Scanner

{% hint style="warning" %}
PHP Security Scanner is a subscriber-only tool for authorized security testing, secure code review, and defensive hardening. Do not run it against systems or source code you are not permitted to assess.
{% endhint %}

## What It Is

PHP Security Scanner is a static analysis workflow for reviewing PHP projects without executing the application code. It focuses on dangerous functions, risky language constructs, unsafe configuration, and privilege escalation indicators that commonly turn a simple PHP bug into remote code execution, file disclosure, credential exposure, or local server compromise.

The scanner should not treat every dangerous function as an automatic vulnerability. A finding becomes meaningful when a risky sink is reachable from untrusted input, weak configuration, writable paths, unsafe uploads, dynamic includes, or privileged execution context.

## Core Goals

| Goal | What the Scanner Looks For |
|---|---|
| Dangerous PHP functions | Execution, dynamic code evaluation, file access, network access, deserialization, dynamic callbacks, and risky process control |
| Source-to-sink paths | User-controlled data flowing from request, cookie, file, database, queue, CLI argument, or environment input into dangerous sinks |
| Exploitation context | Whether a risky function can lead to RCE, LFI/RFI, SSRF, arbitrary file write, object injection, data disclosure, or privilege escalation |
| Configuration exposure | `disable_functions`, `open_basedir`, `allow_url_fopen`, `allow_url_include`, upload settings, error display, and session/cookie hardening |
| Server privilege clues | SUID PHP, sudo rules, cron-executed PHP scripts, writable service paths, world-writable web roots, and secrets readable by the web user |
| Remediation guidance | Safer PHP APIs, allow-list validation, prepared statements, strict upload handling, sandboxing, and least privilege |

## Recommended Placement

Use this page as the product and methodology note:

```text
hacking-tools/web/php-security-scanner.md
```

Keep vulnerability-specific exploitation notes in the existing web and privilege escalation sections:

| Related Area | Use For |
|---|---|
| `web/command-injection/` | Manual validation of command injection behavior |
| `web/file-upload/` | Upload workflows and web shell risk validation |
| `web/deserialization/` | PHP object injection and gadget-chain notes |
| `web/path-traversal/` | Local file read and wrapper-driven file access |
| `web/ssrf/` | Server-side request forgery validation |
| `privesc/suid/` | SUID PHP escalation conditions |
| `privesc/sudoers/` | Sudo rules involving PHP or interpreters |
| `privesc/cron-jobs/` | PHP scripts executed by scheduled tasks |

## Safe Scanner Design

The safest architecture is static-first:

1. Parse PHP files into an AST.
2. Build a symbol and call graph.
3. Mark taint sources such as `$_GET`, `$_POST`, `$_COOKIE`, `$_REQUEST`, `$_FILES`, headers, CLI arguments, environment variables, decoded JSON, and database-loaded values.
4. Track data flow into risky sinks.
5. Score severity using reachability, sanitization, configuration, and execution context.
6. Produce remediation and evidence without executing the target PHP code.

{% hint style="info" %}
Never execute uploaded customer code inside the scanner process. If dynamic analysis is later added, run it in an isolated container with strict CPU, memory, network, filesystem, and timeout controls.
{% endhint %}

## Severity Model

| Severity | Pattern |
|---|---|
| Critical | User-controlled input reaches command execution, code evaluation, unsafe deserialization, arbitrary include, arbitrary file write under web root, or privileged PHP execution |
| High | User-controlled file path reaches read/write/delete/copy operations, URL fetch reaches internal services, upload validation can allow executable content, or secrets are exposed |
| Medium | Dangerous function exists but input path is unclear, weak sanitization is used, hardening is missing, or risky wrappers are accepted |
| Low | Informational dangerous function, debug setting, deprecated construct, broad file permission, or framework pattern needing manual review |
| Info | Version, configuration, dependency, or architecture detail that changes risk but is not directly vulnerable |

## Taint Sources

| Source | Examples | Why It Matters |
|---|---|---|
| Request parameters | `$_GET`, `$_POST`, `$_REQUEST` | Most direct path from attacker-controlled input to sink |
| Cookies and sessions | `$_COOKIE`, session values | Often trusted too much and reused in auth, file paths, redirects, or deserialization |
| File uploads | `$_FILES`, temporary upload paths, original filenames | May influence extension, destination path, MIME handling, and post-processing |
| Headers | `$_SERVER['HTTP_*']`, `getallheaders()` | Common SSRF, logging, routing, cache, auth, and command construction inputs |
| Raw body | `file_get_contents('php://input')` | JSON, XML, webhook, and API payload source |
| CLI input | `$argv`, `STDIN`, environment variables | Important for cron, workers, deployment scripts, and local privilege escalation |
| Database or cache | ORM results, Redis, Memcached, serialized columns | Data may be attacker-controlled from a previous request or compromised workflow |
| Filesystem | Config files, temporary files, imported CSV/XML/YAML | Local attackers may alter writable files consumed by privileged scripts |

## High-Risk Sinks

### Command Execution

| Function or Construct | Risk | Scanner Rule |
|---|---|---|
| `system()` | Executes an external program and may print output | Critical if any argument contains tainted data |
| `exec()` | Executes an external program and can capture output | Critical if command string is constructed dynamically |
| `shell_exec()` | Executes through the shell and returns output | Critical when used with request, file, or database input |
| `passthru()` | Executes and outputs raw command data | Critical for binary output and direct response exposure |
| `proc_open()` | Opens a process with pipes | Critical when command or descriptors are dynamic |
| `popen()` | Opens a process file pointer | Critical when command is attacker-influenced |
| `pcntl_exec()` | Replaces the current process | Critical in CLI, cron, SUID, sudo, or worker contexts |
| Backticks | Shell execution shorthand | Critical when interpolated variables are present |

**Detection notes**

* Flag any command execution function immediately.
* Escalate severity when input reaches the command through concatenation, interpolation, `sprintf()`, arrays joined into strings, or wrapper helpers.
* Lower severity only when the command is constant and all arguments are selected from a strict allow-list.
* Prefer remediation that removes shell usage entirely. OWASP recommends using built-in library functions instead of OS commands whenever possible.

### Code Evaluation

| Function or Construct | Risk | Scanner Rule |
|---|---|---|
| `eval()` | Evaluates a string as PHP code | Critical unless the evaluated code is static and justified |
| `assert()` | Historical risk in PHP versions before 8.0 when strings could be evaluated | High for legacy codebases and compatibility layers |
| `create_function()` | Deprecated in PHP 7.2 and removed in PHP 8.0; evaluates code strings | High in old applications and plugins |
| `preg_replace()` with `/e` | Deprecated in PHP 5.5 and removed in PHP 7.0 | High in legacy applications |
| `mb_ereg_replace()` with `e` option | Replacement can be evaluated as PHP expression in affected usage | High when replacement or pattern is dynamic |

**Detection notes**

* Treat string-built PHP code as a critical design smell.
* Flag template engines, plugin systems, and formula builders that compile user-controlled text into PHP.
* Prefer closures, allow-listed dispatch tables, template sandboxing, or explicit expression parsers.

### Dynamic Includes and File Loading

| Function or Construct | Risk | Scanner Rule |
|---|---|---|
| `include`, `include_once` | Loads and executes PHP files | Critical when path is user-controlled |
| `require`, `require_once` | Loads and executes PHP files | Critical when path is user-controlled |
| `file_get_contents()` | Reads local files or URLs depending on wrappers/config | High when path or URL is user-controlled |
| `readfile()` | Reads a file directly to output | High for file disclosure |
| `fopen()`, `file()`, `SplFileObject` | Open local or remote resources | High when path, scheme, or wrapper is dynamic |
| `copy()`, `rename()`, `move_uploaded_file()` | Can move attacker-controlled files | High when destination is dynamic or web-accessible |

**Detection notes**

* Flag path concatenation with request parameters.
* Flag accepted wrappers such as `php://`, `phar://`, `data://`, `http://`, `ftp://`, `zip://`, and `expect://` where supported.
* Escalate when `allow_url_include` or `allow_url_fopen` is enabled and dynamic paths exist.
* Prefer fixed template maps, canonicalization, extension allow-lists, and paths outside the web root.

### File Write, Delete, and Permission Changes

| Function | Risk | Scanner Rule |
|---|---|---|
| `file_put_contents()` | Arbitrary write or web-accessible file creation | Critical if filename and content are tainted |
| `fwrite()`, `fputs()` | File write through handles | High when handle originates from tainted path |
| `unlink()` | File deletion | High when path is tainted |
| `chmod()`, `chown()`, `chgrp()` | Permission or ownership manipulation | High in deployment scripts and admin panels |
| `mkdir()`, `rmdir()` | Directory creation/deletion | Medium to high based on path control |
| `touch()` | File creation or timestamp changes | Medium unless used in privileged paths |

**Detection notes**

* Treat writes under public web directories as high-risk.
* Escalate when upload names, archive extraction paths, or user IDs influence destination paths.
* Check for symlink handling, path traversal, extension confusion, and missing canonical path verification.

### Deserialization and Object Injection

| Function or Feature | Risk | Scanner Rule |
|---|---|---|
| `unserialize()` | PHP object injection when input is untrusted | Critical when input can be attacker-controlled |
| `Phar` metadata parsing | Can trigger object deserialization paths in vulnerable patterns | High when `phar://` paths are accepted |
| Magic methods | `__wakeup`, `__destruct`, `__toString`, `__call`, `__invoke` | High when classes perform file, command, SQL, network, or template actions |
| Session serializers | Custom session handlers or serialized storage | Medium to high based on data source |

**Detection notes**

* Flag every `unserialize()` call.
* Escalate when the input source is request, cookie, upload, database field, cache, queue, or signed-but-not-encrypted client data.
* Prefer JSON for data transport, strict schema validation, and `allowed_classes` restrictions when legacy deserialization cannot be removed.
* Map magic methods and autoloaded classes because exploitation depends on reachable behavior, not only the `unserialize()` call.

### Network and SSRF-Prone Functions

| Function or Extension | Risk | Scanner Rule |
|---|---|---|
| `file_get_contents()` with URL | SSRF, metadata service access, internal host probing | High when URL is tainted |
| `fopen()` with URL | SSRF or remote file access | High when URL is tainted |
| `curl_exec()` | SSRF, redirect abuse, protocol confusion | High when URL or headers are tainted |
| `fsockopen()`, `pfsockopen()` | Raw network access | High in proxy or webhook features |
| `stream_socket_client()` | Internal network reachability | High when host or scheme is dynamic |
| `SoapClient` | SSRF-like request generation in some flows | Medium to high |

**Detection notes**

* Flag user-controlled URLs, hosts, ports, protocols, and redirects.
* Require allow-listed schemes, domains, ports, DNS/IP validation, redirect policy, and network egress controls.
* Treat cloud metadata IP ranges, loopback, link-local, private ranges, and UNIX sockets as blocked destinations.

### Database and Injection Sinks

| Sink | Risk | Scanner Rule |
|---|---|---|
| `mysqli_query()` | SQL injection when query is string-built | High when tainted input reaches SQL |
| `mysqli_multi_query()` | Multiple statement execution | High or critical when dynamic |
| `PDO::query()` | SQL injection when raw query includes tainted input | High |
| `PDO::exec()` | SQL injection or destructive queries | High |
| ORM raw query helpers | Framework-specific SQL injection | High when interpolation is used |

**Detection notes**

* Flag SQL strings built with concatenation, interpolation, `sprintf()`, or templating.
* Prefer prepared statements and parameterized queries.
* Treat manual escaping as lower confidence than parameterization.

### Dynamic Dispatch and Callback Abuse

| Function or Pattern | Risk | Scanner Rule |
|---|---|---|
| `call_user_func()` | Invokes a dynamic callback | Medium to high when callback name is tainted |
| `call_user_func_array()` | Invokes a callback with dynamic args | Medium to high |
| Variable functions | `$fn($arg)` | High when `$fn` is tainted |
| Dynamic methods | `$object->$method()` | High when method name is tainted |
| `ReflectionFunction`, `ReflectionMethod` | Dynamic invocation | Medium to high |
| `register_shutdown_function()` | Deferred execution path | Medium when callback or args are dynamic |

**Detection notes**

* Treat dynamic callback names as dispatch surfaces.
* Reduce severity when callbacks are selected from a hard-coded allow-list.
* Escalate when a dynamic callback can reach execution, file, network, database, or template sinks.

### Upload and Archive Handling

| Function or Pattern | Risk | Scanner Rule |
|---|---|---|
| `move_uploaded_file()` | Saves user-provided files | High if destination is public or extension validation is weak |
| `getimagesize()`, MIME checks | Often used as incomplete validation | Medium when used alone |
| Original filename reuse | Path traversal, extension confusion, overwrite | High |
| `ZipArchive::extractTo()` | Zip slip or arbitrary write | High when archive entries are not canonicalized |
| Image processing | Parser vulnerabilities or polyglot files | Medium to high based on toolchain |

**Detection notes**

* Require extension allow-lists, generated filenames, size limits, MIME validation, content validation, and storage outside the web root.
* Flag double extensions, case-sensitive bypass risk, null-byte legacy assumptions, and direct serving from upload directories.
* Require malware scanning and asynchronous processing for high-risk file types.

### Information Disclosure

| Function or Setting | Risk | Scanner Rule |
|---|---|---|
| `phpinfo()` | Exposes environment, modules, paths, and config | Medium to high if reachable in production |
| `var_dump()`, `print_r()` | Data disclosure | Low to high depending on content |
| `debug_backtrace()` | Path, argument, and secret exposure | Medium |
| `display_errors` | Production stack traces and paths | Medium |
| `expose_php` | Version disclosure | Low |
| Verbose exception pages | Secrets and internal routing | Medium |

**Detection notes**

* Escalate when secrets, tokens, database credentials, filesystem paths, or internal URLs may appear.
* Recommend centralized logging with redaction and production-safe error pages.

## PHP Configuration Checks

| Directive | Risk When Weak | Recommended Scanner Behavior |
|---|---|---|
| `disable_functions` | Command execution functions remain available | Report missing controls, but do not rely on this as the only defense |
| `open_basedir` | PHP can access broader filesystem paths | Flag absent or overly broad values |
| `allow_url_fopen` | File functions can open URLs | Escalate SSRF and remote read findings |
| `allow_url_include` | Include/require may load URL-aware resources | Critical when enabled |
| `display_errors` | Production errors leak paths and internals | Flag as production misconfiguration |
| `log_errors` | Missing server-side error visibility | Recommend enabled with protected logs |
| `expose_php` | PHP version disclosure | Recommend disabled |
| `file_uploads` | Upload surface exists | Pair with size, destination, and validation checks |
| `upload_max_filesize` / `post_max_size` | Oversized upload DoS or storage abuse | Flag if excessive for business need |
| `session.cookie_httponly` | JavaScript can read session cookies | Recommend enabled |
| `session.cookie_secure` | Cookies may travel over HTTP | Recommend enabled for HTTPS sites |
| `session.cookie_samesite` | CSRF exposure is easier | Recommend explicit `Lax` or `Strict` depending on app flow |

## Privilege Escalation Mapping

PHP findings become more serious when PHP runs with elevated local privileges or writes into privileged execution paths.

| Condition | Why It Matters | Scanner Signal |
|---|---|---|
| SUID PHP binary | PHP can execute with file owner privileges | Report as critical when present |
| Sudo rule allows PHP | User may execute PHP as another user | Report command and user mapping |
| Root-owned cron runs writable PHP | Writable script can become privileged execution | Critical if web user or low-privileged user can write it |
| Web root writable by PHP user | Upload or write bug can become executable code | High to critical |
| Shared hosting weak isolation | One site can read or affect another | High when permissions are broad |
| Composer scripts run in deployment | Package scripts may execute during install/update | Medium to high depending on privileges |
| World-readable secrets | App credentials enable lateral movement | High if database, cloud, SSH, or API credentials are exposed |

## Detection Rule Catalog

Use these as starting rules for a custom scanner. The best implementation should parse PHP instead of using only regex.

| Rule ID | Severity | Pattern |
|---|---|---|
| `PHP-CMD-001` | Critical | Tainted input reaches `system`, `exec`, `shell_exec`, `passthru`, `proc_open`, `popen`, `pcntl_exec`, or backticks |
| `PHP-EVAL-001` | Critical | Tainted input reaches `eval` or legacy string-evaluating constructs |
| `PHP-INCL-001` | Critical | Tainted input controls `include`, `require`, `include_once`, or `require_once` |
| `PHP-DESER-001` | Critical | Tainted input reaches `unserialize` |
| `PHP-WRITE-001` | Critical | Tainted filename and content reach `file_put_contents` under a public or executable path |
| `PHP-UPLOAD-001` | High | Uploaded file destination uses original filename, weak extension checks, or public storage |
| `PHP-SSRF-001` | High | Tainted URL reaches `curl_exec`, `file_get_contents`, `fopen`, `fsockopen`, or stream clients |
| `PHP-SQL-001` | High | Tainted input reaches raw SQL execution without prepared statements |
| `PHP-PATH-001` | High | Tainted path reaches file read, delete, rename, copy, archive extract, or permission functions |
| `PHP-CALLBACK-001` | High | Tainted callback or method name reaches dynamic invocation |
| `PHP-CONFIG-001` | High | `allow_url_include` is enabled |
| `PHP-CONFIG-002` | Medium | `allow_url_fopen` is enabled and URL sinks exist |
| `PHP-CONFIG-003` | Medium | `open_basedir` is absent or too broad for shared hosting |
| `PHP-DEBUG-001` | Medium | `phpinfo`, verbose errors, or debug output is reachable in production |
| `PHP-PRIV-001` | Critical | PHP binary has SUID bit or sudo execution rights |
| `PHP-PRIV-002` | Critical | Writable PHP script is executed by privileged cron/systemd job |

## Suggested Output Format

```json
{
  "id": "PHP-CMD-001",
  "severity": "critical",
  "title": "User-controlled input reaches OS command execution",
  "file": "app/Controllers/ReportController.php",
  "line": 84,
  "source": "$_POST['format']",
  "sink": "shell_exec",
  "confidence": "high",
  "impact": "Remote command execution as the web server user",
  "remediation": "Replace shell execution with a PHP library API or strict allow-listed command arguments.",
  "references": [
    "https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html",
    "https://www.php.net/manual/en/ref.exec.php"
  ]
}
```

## Manual Review Workflow

1. Identify PHP version, framework, web server user, document root, upload paths, and deployment model.
2. Run the scanner on the full repository, including Composer packages only when vendor code is modified or directly reachable.
3. Review critical sinks first: command execution, code evaluation, dynamic includes, deserialization, file writes, and SSRF.
4. Confirm whether each finding has a source-to-sink path from user-controlled input.
5. Check whether sanitization is allow-list based, context-aware, and applied before the sink.
6. Review configuration and runtime context to decide whether the impact is web-only, filesystem-level, or local privilege escalation.
7. Document evidence with file, line, source, sink, data path, impact, and remediation.

## False Positive Reduction

| Situation | How to Triage |
|---|---|
| Constant command string | Lower severity if no dynamic arguments are used and execution is necessary |
| Allow-listed dispatch | Lower severity when input maps to fixed handlers and cannot select arbitrary functions |
| Sanitized paths | Confirm canonicalization with `realpath()` and directory boundary checks |
| Prepared statements | Lower SQL injection risk if placeholders are used correctly for values |
| Internal-only CLI script | Keep finding, but score by who can influence input and who executes the script |
| Legacy dead code | Mark as low or informational if unreachable and scheduled for removal |

## Remediation Patterns

| Risk | Safer Pattern |
|---|---|
| OS command execution | Use native PHP/library APIs; if unavoidable, use fixed commands and allow-listed arguments |
| Code evaluation | Remove `eval`; use closures, explicit parsers, or safe template engines |
| Dynamic include | Map user choices to fixed file paths; never include raw request-controlled paths |
| File reads | Canonicalize with `realpath()`, enforce directory boundaries, and reject wrappers |
| File writes | Generate server-side filenames, store outside web root, and set strict permissions |
| Uploads | Allow-list extensions, validate content, rename files, scan files, and serve through controlled handlers |
| Deserialization | Use JSON or typed DTOs; if unavoidable, restrict `allowed_classes` and authenticate data integrity |
| SSRF | Allow-list destinations, block private IP ranges, disable unexpected schemes, and enforce egress rules |
| SQL injection | Use prepared statements and parameterized queries |
| Debug exposure | Disable production debug output and redact logs |
| Privilege escalation | Remove SUID/sudo PHP paths, fix ownership, and separate web user from deployment user |

## Premium Feature Ideas

| Feature | Value |
|---|---|
| Function risk map | Fast overview of dangerous PHP function usage by severity |
| Source-to-sink graph | Shows how input reaches sensitive operations |
| PHP version mode | Adjusts findings for PHP 5.x, 7.x, 8.x, and deprecated/removed functions |
| Config analyzer | Reviews `php.ini`, `.user.ini`, Apache, Nginx, and FPM pool settings |
| Upload risk analyzer | Detects unsafe extension checks, public paths, and archive extraction issues |
| Privilege escalation view | Highlights SUID, sudo, cron, writable scripts, and secret exposure |
| SARIF export | Lets findings appear in GitHub code scanning or CI dashboards |
| Report builder | Generates subscriber-ready remediation reports with evidence |
| Framework profiles | Adds Laravel, Symfony, WordPress, Drupal, and custom MVC rules |
| Rule tuning | Lets subscribers suppress accepted risk and add organization-specific sinks |

## Implementation Notes

| Layer | Recommendation |
|---|---|
| Parser | Use AST parsing instead of pure regex for reliable function calls, namespaces, methods, and variables |
| Taint engine | Track assignments, concatenation, interpolation, array access, object properties, return values, and framework request helpers |
| Rule format | Store rules in JSON/YAML with ID, title, severity, sink, source, sanitizer, confidence, and references |
| Reporting | Include file, line, snippet, source, sink, path, confidence, impact, and fix |
| Safety | Never execute target code; unpack archives in a sandbox; limit file count, depth, and size |
| CI | Support JSON and SARIF output for automation |
| Privacy | Do not store customer source by default; encrypt temporary artifacts and expire scan data |

## Minimal Rule Schema

```yaml
id: PHP-CMD-001
title: User-controlled input reaches OS command execution
severity: critical
language: php
sources:
  - $_GET
  - $_POST
  - $_REQUEST
  - $_COOKIE
  - $_FILES
  - php://input
sinks:
  - system
  - exec
  - shell_exec
  - passthru
  - proc_open
  - popen
  - pcntl_exec
sanitizers:
  - strict_allow_list
  - fixed_dispatch_map
confidence: high
remediation: Replace shell execution with native PHP APIs or strict allow-listed arguments.
```

## Scanner Checklist

* Parse all `.php`, `.inc`, `.phtml`, `.module`, `.theme`, and framework-specific PHP files.
* Detect Composer autoloaders, framework routes, controllers, console commands, jobs, and scheduled tasks.
* Identify all request, cookie, header, upload, raw body, CLI, environment, database, and file-based input sources.
* Identify all command execution, code execution, file, network, SQL, deserialization, upload, callback, and debug sinks.
* Trace tainted values across assignments, function calls, object properties, arrays, helper methods, and template rendering.
* Score findings with PHP version, configuration, web root, permissions, and privilege context.
* Generate remediation based on the exact sink category.
* Export a clean report for subscribers.

## References

{% embed url="https://www.php.net/manual/en/ref.exec.php" %}

{% embed url="https://www.php.net/manual/en/function.eval.php" %}

{% embed url="https://www.php.net/manual/en/function.unserialize.php" %}

{% embed url="https://www.php.net/manual/en/function.assert.php" %}

{% embed url="https://www.php.net/manual/en/function.create-function.php" %}

{% embed url="https://www.php.net/manual/en/wrappers.php" %}

{% embed url="https://www.php.net/manual/en/filesystem.configuration.php" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/PHP_Configuration_Cheat_Sheet.html" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html" %}

{% embed url="https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html" %}

{% embed url="https://owasp.org/www-community/Source_Code_Analysis_Tools" %}

{% embed url="https://owasp.org/www-community/controls/Static_Code_Analysis" %}

{% embed url="https://psalm.dev/docs/security_analysis/" %}
