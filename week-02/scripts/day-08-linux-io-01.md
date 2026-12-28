## 1. What is Input and Output in Linux?

Input and Output (I/O) refers to how a program receives information and produces results.

- **Input:** Data provided to a program.
- **Output:** Information produced by a program.
- **Error:** Messages generated when something goes wrong during execution.

In Linux, programs normally communicate through three standard data streams:

1. Standard Input (stdin)
2. Standard Output (stdout)
3. Standard Error (stderr)

These streams allow programs to communicate with the terminal, files, and other programs.

### How does Linux I/O work?

1. A user provides input through the keyboard, a file, or another program.
2. The program reads the input through standard input.
3. The program processes the received data.
4. The program sends normal results through standard output.
5. Error messages are sent through standard error.
6. Linux allows these streams to be redirected or connected to other programs.

---

## 2. Understanding the Three Standard Streams

Every normal Linux process starts with three standard file descriptors.

| Stream | File Descriptor | Purpose | Default Destination |
|---|---:|---|---|
| stdin | 0 | Receives input | Keyboard |
| stdout | 1 | Displays normal output | Terminal |
| stderr | 2 | Displays error messages | Terminal |

### 2.1 Standard Input (stdin)

**Purpose:** Provides data to a program.

By default, standard input receives information from the keyboard.

Example:

```bash
cat
```

Now type:

```text
Hello Linux
```

Output:

```text
Hello Linux
```

Press `Ctrl + D` to indicate the end of input and exit.

**Working Principle:**

1. `cat` starts and waits for input.
2. The keyboard provides data through stdin.
3. `cat` reads the received data.
4. It sends the same data to stdout.
5. The terminal displays the result.

### 2.2 Standard Output (stdout)

**Purpose:** Sends normal program results to the terminal or another destination.

Example:

```bash
echo "Hello Linux"
```

Output:

```text
Hello Linux
```

**Working Principle:**

1. The `echo` command receives the text.
2. It writes the text to stdout.
3. The terminal receives and displays the output.

### 2.3 Standard Error (stderr)

**Purpose:** Sends error messages separately from normal program output.

Example:

```bash
ls /directory_that_does_not_exist
```

Possible output:

```text
ls: cannot access '/directory_that_does_not_exist': No such file or directory
```

This error message is written to stderr.

**Why are stdout and stderr separate?**

Because normal results and error messages may need different destinations.

For example, you can save normal output in a file while still displaying errors in the terminal.

---