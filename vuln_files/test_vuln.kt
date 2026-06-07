import java.lang.Runtime
import java.security.MessageDigest

fn executePayload(userInput: String) {
    // ❌ Local Command Injection Vector
    Runtime.getRuntime().exec(userInput)

    // ❌ Weak Cryptographic Signature Standard (MD5 Broken Hash)
    val md = MessageDigest.getInstance("MD5")
}
