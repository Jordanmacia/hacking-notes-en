---
title: "iOS Security Cheat Sheet: IPA, Keychain and TLS Pinning"
description: >-
  iOS app testing commands for IPA inspection, entitlements, Objection, TLS pinning, Keychain data, jailbreak checks and embedded secrets.
icon: apple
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

# iOS App Security

## iOS App Security — Cheat Sheet

{% hint style="info" %}
**What is iOS App Security?**

iOS app security examines how an application stores data, trusts network peers, handles links and uses platform entitlements. Static bundle review and runtime observation reveal different behavior, and some checks require an instrumented device.
{% endhint %}

Static bundle commands labeled macOS use Apple tooling. Frida examples require a reachable device and instrumentation support; `observe.js` is a script you supply. Database and plist paths refer to copied application data.

<details open>

<summary>Environment &amp; IPA Acquisition</summary>

{% code title="Needs frida-server running on a jailbroken device (installed via the Cydia/Sileo repo build.frida.re) and the frida-tools pip package on the host." overflow="wrap" %}
```text
frida-ps -Uai
```
{% endcode %}

{% code title="-f spawns + holds; -U is USB. Drop generated stubs in __handlers__/ to edit on-the-fly." overflow="wrap" %}
```text
frida-trace -U -f com.target.app -m "-[NSURLSession *]"
```
{% endcode %}

{% code title="App Store IPAs are encrypted at rest; you must decrypt from a running process. AESKey/cryptid is stripped from the LC_ENCRYPTION_INFO load command after dump." overflow="wrap" %}
```text
frida-ios-dump -u user -p pass com.target.app
```
{% endcode %}

{% code title="An IPA is just a zip. embedded.mobileprovision reveals the team ID, entitlements, and provisioned device UDIDs." overflow="wrap" %}
```bash
unzip -q app.ipa -d app_extracted && ls app_extracted/Payload/*.app
```
{% endcode %}

{% code title="cryptid 0 = decrypted (e.g. after frida-ios-dump or a sideloaded/dev build). Use otool from Xcode command line tools." overflow="wrap" %}
```text
otool -l Payload/Target.app/Target | grep -A4 LC_ENCRYPTION_INFO
```
{% endcode %}

{% code title="libimobiledevice (idevice* tools) talks lockdownd directly; great for non-jailbroken recon and crash-log pulls." overflow="wrap" %}
```text
ideviceinstaller -l   # or: cfgutil get installedApps
```
{% endcode %}

{% code title="get-task-allow=true indicates a development build that a debugger (and Frida via ptrace) can attach to without a jailbreak." overflow="wrap" %}
```text
security cms -D -i embedded.mobileprovision
```
{% endcode %}

</details>

<details open>

<summary>Objection Runtime Exploration</summary>

{% code title="Objection is a Frida wrapper; use -g for gadget/bundle id. Add --startup-command &#x27;ios sslpinning disable&#x27; to auto-run on launch." overflow="wrap" %}
```bash
objection -g com.target.app explore
```
{% endcode %}

{% code title="Often the juicy logic — pinning, crypto, device fingerprinting — lives in a vendored framework, not the main binary." overflow="wrap" %}
```bash
ios bundles list_frameworks
```
{% endcode %}

{% code title="Filter noise with: ios hooking search classes Login (matches class names containing &#x27;Login&#x27;)." overflow="wrap" %}
```bash
ios hooking list classes
```
{% endcode %}

{% code title="Use the resulting selector verbatim in &#x27;ios hooking set return_value&#x27; or a Frida ObjC.classes call." overflow="wrap" %}
```bash
ios hooking list class_methods LoginViewController
```
{% endcode %}

{% code title="The single most useful command for understanding flow — watch login/checkout, then read the captured plaintext credentials/tokens." overflow="wrap" %}
```bash
ios hooking watch class LoginViewController --dump-args --dump-return --dump-backtrace
```
{% endcode %}

{% code title="Works for BOOL returns. For more complex checks, fall back to a custom replace() in Frida JS." overflow="wrap" %}
```bash
ios hooking set return_value "-[JailbreakDetector isJailbroken]" false
```
{% endcode %}

{% code title="Apps that &#x27;securely&#x27; clear UI fields often leave secrets resident in NSString/NSData heap allocations." overflow="wrap" %}
```text
memory dump all /tmp/app_mem.bin   ;  memory search 41424344 --string
```
{% endcode %}

{% code title="&#x27;ios ui dump&#x27; reveals secure-text-entry flags and off-screen debug controls; bypass client-side button disabling here." overflow="wrap" %}
```bash
ios cookies get   ;  ios ui dump   ;  ios ui screenshot shot.png
```
{% endcode %}

</details>

<details open>

<summary>SSL/TLS Pinning Bypass</summary>

{% code title="First thing to try. If traffic still doesn&#x27;t appear in Burp, the app uses a custom/native pinning layer — move to Frida or static patching." overflow="wrap" %}
```bash
ios sslpinning disable
```
{% endcode %}

{% code title="Covers SecTrustEvaluate / X509TrustManager equivalents. Codeshare scripts can change — pin a local copy for repeatable engagements." overflow="wrap" %}
```bash
frida -U --codeshare pcipolloni/universal-ssl-pinning-bypass-with-frida -f com.target.app
```
{% endcode %}

{% code title="Modern iOS networking pins inside BoringSSL (libboringssl.dylib). ssl_verify_ok = 0; many bypass scripts just force the callback to return 0." overflow="wrap" %}
```javascript
Interceptor.attach(Module.findExportByName('libboringssl.dylib','SSL_CTX_set_custom_verify'), { onEnter(a){ a[2]=Module.findExportByName(null,'SSL_get_psk_identity'); } })
```
{% endcode %}

{% code title="SecTrustEvaluate is deprecated; newer apps call SecTrustEvaluateWithError. Returning 1 (true) accepts any presented certificate." overflow="wrap" %}
```javascript
Interceptor.replace(Module.findExportByName('Security','SecTrustEvaluateWithError'), new NativeCallback(()=>1, 'int', ['pointer','pointer']))
```
{% endcode %}

{% code title="TrustKit is a widely embedded pinning library; identify it via &#x27;ios bundles list_frameworks&#x27; showing TrustKit before hooking." overflow="wrap" %}
```text
ObjC.classes.TrustKit['+ sharedInstance'] ... swizzle pinningValidator to TSKTrustDecisionShouldAllowConnection
```
{% endcode %}

{% code title="On iOS 10.3+ a profile-installed CA also needs the manual &#x27;Enable Full Trust&#x27; toggle. Pinning bypass + trusted CA = readable traffic." overflow="wrap" %}
```text
Install Burp CA: Settings > General > About > Certificate Trust Settings > enable full trust
```
{% endcode %}

{% code title="Survives anti-Frida checks since no instrumentation is attached. Re-sign with ldid (jailbroken) or codesign + your dev cert (sideload)." overflow="wrap" %}
```text
Patch __TEXT pinning check with a hex editor (e.g. flip TBNZ to NOP) and re-sign with ldid -S
```
{% endcode %}

</details>

<details open>

<summary>Keychain &amp; Local Data Storage</summary>

{% code title="Check the accessibility attribute: kSecAttrAccessibleAlways / WhenUnlocked items survive reboot; AfterFirstUnlock leaks tokens to background access." overflow="wrap" %}
```bash
ios keychain dump
```
{% endcode %}

{% code title="Grep the output for &#x27;access_control&#x27; to flag items NOT protected by Face/Touch ID (kSecAccessControlUserPresence missing)." overflow="wrap" %}
```bash
ios keychain dump --json /tmp/keychain.json
```
{% endcode %}

{% code title="Stored unencrypted in Library/Preferences/&lt;bundle&gt;.plist. Anything here is recoverable from a backup, no jailbreak needed." overflow="wrap" %}
```bash
ios nsuserdefaults get
```
{% endcode %}

{% code title="&#x27;env&#x27; prints the container roots. Caches/ often holds unencrypted API responses; Documents/ holds user-generated files and SQLite DBs." overflow="wrap" %}
```bash
env  →  cd <Documents>  →  ls -la   (inside objection)
```
{% endcode %}

{% code title="Binary plists are auto-converted to readable XML. Pair with &#x27;file download&#x27; to exfil the raw plist for the report." overflow="wrap" %}
```bash
ios plist cat Library/Preferences/com.target.app.plist
```
{% endcode %}

{% code title="Core Data writes a .sqlite file. WAL mode means recent rows may live in app.db-wal — pull all three (.db, -wal, -shm)." overflow="wrap" %}
```text
sqlite3 Documents/app.db '.tables'  ;  sqlite3 app.db 'SELECT * FROM users;'
```
{% endcode %}

{% code title="Open with Realm Studio. If encrypted, the 64-byte key is often in the Keychain — dump it first, then decrypt." overflow="wrap" %}
```bash
file download Documents/cache.realm /tmp/cache.realm
```
{% endcode %}

{% code title="An app should blur/hide sensitive views on willResignActive. If it doesn&#x27;t, plaintext screens persist in Snapshots/ until overwritten." overflow="wrap" %}
```bash
ls -la Library/Caches/Snapshots/   # app backgrounding screenshots
```
{% endcode %}

</details>

<details open>

<summary>Jailbreak &amp; Anti-Tamper Detection Bypass</summary>

{% code title="Run at spawn so the bypass is active before the app&#x27;s first detection routine fires. Covers the most common 80% of checks." overflow="wrap" %}
```bash
objection -g com.target.app explore --startup-command "ios jailbreak disable"
```
{% endcode %}

{% code title="Hook -[NSFileManager fileExistsAtPath:] and return NO for any path containing these known jailbreak markers." overflow="wrap" %}
```text
Add /Applications/Cydia.app, /bin/bash, /etc/apt, /private/var/lib/apt to a path blocklist hook
```
{% endcode %}

{% code title="Returning -1 simulates the sandbox-denied behavior. Also hook system() and popen() which detectors use the same way." overflow="wrap" %}
```javascript
Interceptor.replace(Module.findExportByName(null,'fork'), new NativeCallback(()=>-1,'int',[]))
```
{% endcode %}

{% code title="Some apps bypass NSFileManager and call libc stat directly to dodge ObjC hooks — patch at the native layer." overflow="wrap" %}
```javascript
Interceptor.attach(Module.findExportByName(null,'stat'), { onLeave(r){ /* clear results for /Applications/Cydia.app */ } })
```
{% endcode %}

{% code title="canOpenURL: for a jailbreak app&#x27;s scheme returning YES is a strong jailbreak signal; force NO for those schemes only." overflow="wrap" %}
```text
Hook -[NSURL canOpenURL:] / UIApplication to return NO for cydia:// undecimus:// sileo:// zbra://
```
{% endcode %}

{% code title="Tweak-based bypass survives anti-Frida checks too. Add the target&#x27;s bundle id to the tweak&#x27;s allow/hide list." overflow="wrap" %}
```text
Use Liberty Lite / Shadow / A-Bypass tweak from a jailbreak repo
```
{% endcode %}

{% code title="Start frida-server on a non-default port (frida-server -l 0.0.0.0:5555) and attach with frida -H to dodge the port-scan check." overflow="wrap" %}
```text
Check for / disable anti-Frida: scan for 'frida', port 27042, and gum-js-loop thread before hooking
```
{% endcode %}

{% code title="Find the single decision function (often returning a threat bitmask) via &#x27;ios hooking watch&#x27; during a deliberate tamper, then pin its return." overflow="wrap" %}
```text
RASP/integrity bypass: hook the SDK callback that reports 'tampered=true' to return clean state
```
{% endcode %}

</details>

<details open>

<summary>Static Analysis &amp; Secret Hunting</summary>

{% code title="Only works on a DECRYPTED binary (cryptid 0). For Swift-heavy apps use &#x27;swift-demangle&#x27; on symbols or dsdump for the Swift metadata." overflow="wrap" %}
```text
class-dump -H Payload/Target.app/Target -o headers/
```
{% endcode %}

{% code title="AKIA… is an AWS access key id; also grep for firebaseio.com, amazonaws.com, and Google maps/API key patterns (AIza...)." overflow="wrap" %}
```bash
strings -a Payload/Target.app/Target | grep -iE 'http(s)?://|api[_-]?key|secret|bearer|AKIA[0-9A-Z]{16}'
```
{% endcode %}

{% code title="-zz pulls strings from all sections including __cstring and __const where hardcoded credentials commonly hide." overflow="wrap" %}
```text
rabin2 -zzq Payload/Target.app/Target | grep -iE 'password|token|jwt|private[_-]?key'
```
{% endcode %}

{% code title="NSAllowsArbitraryLoads=true disables ATS (cleartext allowed). Custom CFBundleURLSchemes enable deep-link / scheme-hijack testing." overflow="wrap" %}
```text
plutil -p Payload/Target.app/Info.plist | grep -iE 'NSAppTransportSecurity|URLSchemes|UIFileSharing|NSAllowsArbitraryLoads'
```
{% endcode %}

{% code title="keychain-access-groups reveals shared Keychain with sibling apps; associated-domains shows universal-link domains to test for hijack." overflow="wrap" %}
```text
codesign -d --entitlements :- Payload/Target.app
```
{% endcode %}

{% code title="Confirms PIE, stack canary, ARC, and encryption flags in one view. Use as the baseline, then verify findings manually." overflow="wrap" %}
```text
MobSF: docker run -p 8000:8000 opensecurity/mobile-security-framework-mobsf, then upload the IPA
```
{% endcode %}

{% code title="kSecAttrAccessibleAlways is deprecated/insecure (data readable when locked). ECB and hardcoded IVs are reportable crypto findings." overflow="wrap" %}
```bash
grep -rE 'kCCAlgorithmAES|ECB|kSecAttrAccessibleAlways' headers/ source/
```
{% endcode %}

{% code title="Missing PIE in the otool -hv flags = no ASLR (reportable). NSLog symbols in a release build often mean sensitive data hits the device log." overflow="wrap" %}
```text
nm Payload/Target.app/Target | grep -iE 'NSLog|_objc_msgSend' ; otool -hv Target | grep PIE
```
{% endcode %}

</details>
