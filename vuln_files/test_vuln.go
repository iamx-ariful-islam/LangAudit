package main

import (
	"crypto/md5"
	"crypto/tls"
	"net/http"
	"os/exec"
)

func main() {
	userInput := "whoami"

	// ❌ Remote Code Execution via OS Command
	exec.Command("bash", "-c", userInput)

	// ❌ Insecure TLS Configuration (Bypasses verification)
	_ = &tls.Config{InsecureSkipVerify: true}

	// ❌ Weak Cryptographic Hash Function
	_ = md5.New()

	// ❌ Insecure Server Network Listener
	http.ListenAndServe(":8080", nil)
}
