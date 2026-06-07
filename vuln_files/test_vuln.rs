use std::process::Command;

fn main() {
    let user_data = "whoami";

    // ❌ Insecure Unsafe Block Memory Operations
    unsafe {
        let ptr: *const i32 = std::ptr::null();
        println!("{}", *ptr);
    }

    // ❌ OS Command Execution Vector
    Command::new("sh").arg("-c").arg(user_data).output().unwrap();

    // ❌ Intentional Unhandled Error Panics
    panic!("Critical system error forced!");
}
