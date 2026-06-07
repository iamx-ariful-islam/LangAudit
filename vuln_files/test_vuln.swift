import Foundation

func runAuditExample(input: String) {
    // ❌ Insecure Local Subprocess Command Generation
    let task = Process()
    task.launchPath = "/bin/sh"
    task.arguments = ["-c", input]
    task.launch()

    // ❌ Dangerous Unsafe Pointer Manipulation
    let pointer = UnsafeMutablePointer<Int>.allocate(capacity: 1)
    pointer.deallocate()
}
