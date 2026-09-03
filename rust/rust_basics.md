# What Rust is?

https://rust-lang.org/

Is a high perfoormance language with tbe one of the best productivity code system with means it have great documentation and a friendly compliler. Also is the high level lang so the code where write is simple to read for humans. 

Rust is a compiled programming language. Which means the compilation looks like this: 
source code -> rustc -> machine code -> CPU execution

1) Source code - code u write in Rust. 
2) rustc - is a Rust compiler. It is transalating a Rust lang to computer language
3) machine code - if the program is correct rustc generated a instructions which processor can directly execute

Unlike python is: py code -> py interpreter -> execution

R: is this mean that python code is generating error while executing and rust is collectig errors first then if the progrmam is correct executie it? 

ChatGPT: Python defers many correctness checks until runtime, while Rust deliberately moves many of those checks to compile time. 

- is a pretty good. ;) 

# Installing and creating a project

1) Start with `cargo` - it is main project tool. Cargo handless:
    - compiling
    - dependencies
    - tests
    - pr structure
    - run programs
    - docs
    - publishing packages

    Creating first project: 
        `cargo new hello_rust` - it creates a binary app named hell_rust package, and Cargo.toml for definition of packages and keys
        
        Cargo.toml - describes the project
        toml`[package]
            name = "hello_rust"
            version = "0.1.0"
            edition = "2024"

            [dependencies]`