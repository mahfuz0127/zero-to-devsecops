# Linux Input and Output (I/O)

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

## 3. Output Redirection

Output redirection changes where a command sends its output.

Instead of displaying information in the terminal, you can send it to a file.

### 3.1 `>` – Redirect Standard Output

**Purpose:** Sends standard output to a file.

**Syntax:**

```bash
command > filename
```

Example:

```bash
echo "Hello Linux" > notes.txt
```

Now read the file:

```bash
cat notes.txt
```

Output:

```text
Hello Linux
```

**Working Principle:**

1. The shell sees the `>` operator.
2. It opens the destination file for writing.
3. If the file does not exist, it creates it.
4. If the file already exists, its previous contents are truncated.
5. The command sends its stdout into the file instead of the terminal.

**Important:** `>` overwrites existing file contents.

### 3.2 `>>` – Append Standard Output

**Purpose:** Adds new output to the end of an existing file.

**Syntax:**

```bash
command >> filename
```

Example:

```bash
echo "First line" > notes.txt
echo "Second line" >> notes.txt
echo "Third line" >> notes.txt
```

Read the file:

```bash
cat notes.txt
```

Output:

```text
First line
Second line
Third line
```

**Working Principle:**

- Opens the destination file in append mode.
- Creates the file if it does not exist.
- Preserves existing contents.
- Writes new output at the end.

**Difference between `>` and `>>`:**

| Operator | Function |
|---|---|
| `>` | Overwrites the file |
| `>>` | Appends to the file |

### 3.3 `2>` – Redirect Standard Error

**Purpose:** Sends error messages to a file.

**Syntax:**

```bash
command 2> error.txt
```

Example:

```bash
ls /wrong_directory 2> error.txt
```

Read the error file:

```bash
cat error.txt
```

The error message is stored in `error.txt` instead of appearing in the terminal.

**Working Principle:**

- `2` identifies stderr.
- `>` redirects the specified stream.
- The shell opens or creates the destination file.
- Error messages are written into that file.

### 3.4 `2>>` – Append Error Messages

**Purpose:** Appends error messages to an existing file.

Example:

```bash
ls /wrong_directory 2>> errors.log
```

This preserves previous error messages and adds the new message at the end.

### 3.5 `&>` – Redirect Both Output and Errors

**Purpose:** Redirects both stdout and stderr to the same file in Bash.

Example:

```bash
ls /home /wrong_directory &> output.log
```

Both normal output and error messages are saved in `output.log`.

To append both streams instead:

```bash
ls /home /wrong_directory &>> output.log
```

### 3.6 `2>&1` – Redirect stderr to stdout

**Purpose:** Sends standard error to the same destination as standard output.

Example:

```bash
ls /home /wrong_directory > output.log 2>&1
```

**Working Principle:**

1. `> output.log` redirects stdout to the file.
2. `2>&1` redirects stderr to the current destination of stdout.
3. Both normal output and error messages go into the file.

**Important:** Redirection order matters.

```bash
command > output.log 2>&1
```

Both streams go to the file.

```bash
command 2>&1 > output.log
```

stderr is first connected to the original stdout destination. Only stdout is then redirected to the file.

---

## 4. Input Redirection

Input redirection allows a program to receive data from a file instead of the keyboard.

### 4.1 `<` – Redirect Standard Input

**Purpose:** Reads input from a file.

**Syntax:**

```bash
command < filename
```

Example:

```bash
cat < notes.txt
```

Output:

```text
First line
Second line
Third line
```

**Working Principle:**

1. The shell opens the specified file for reading.
2. It connects the file to the command's stdin.
3. The command reads the file contents as input.
4. The result is processed normally.

Another example:

```bash
wc -l < notes.txt
```

This counts the lines in `notes.txt`.

### 4.2 `<<` – Here Document (Heredoc)

**Purpose:** Provides multiple lines of input directly inside a command.

Example:

```bash
cat << EOF
Hello Linux
Learning input and output
This is a heredoc example
EOF
```

Output:

```text
Hello Linux
Learning input and output
This is a heredoc example
```

**Working Principle:**

1. `<<` tells the shell to read input until it encounters the specified delimiter.
2. The shell collects the input lines.
3. It provides the collected content to the command through stdin.
4. The command processes the input.

The delimiter `EOF` is not special; it is simply a commonly used marker.

### 4.3 `<<<` – Here String

**Purpose:** Provides a single string as input to a command.

Example:

```bash
grep "Linux" <<< "I am learning Linux"
```

Output:

```text
I am learning Linux
```

**Working Principle:**

- The shell takes the provided string.
- It supplies that string to the command through stdin.
- The command processes the input.

---

## 5. Pipes (`|`) – Connecting Commands

**Purpose:** A pipe sends the standard output of one command to the standard input of another command.

**Syntax:**

```bash
command1 | command2
```

### Example 1: Connect `echo` and `grep`

```bash
echo "I am learning Linux" | grep "Linux"
```

Output:

```text
I am learning Linux
```

**Working Principle:**

1. `echo` generates text.
2. The pipe connects echo's stdout to grep's stdin.
3. `grep` receives the text.
4. It searches for the word `Linux`.
5. The matching line is displayed.

### Example 2: Search Through a Directory Listing

```bash
ls | grep "Documents"
```

This displays directory entries containing the word `Documents`.

### Example 3: Count Files

```bash
ls | wc -l
```

**Working Principle:**

- `ls` produces a list.
- The pipe sends the list to `wc`.
- `wc -l` counts the number of lines received.

Note: This is a simple example, but `ls | wc -l` is not a reliable way to count every filesystem entry in all situations.

### Example 4: Multiple Pipes

```bash
cat notes.txt | grep "Linux" | wc -l
```

The data passes through three commands:

1. `cat` reads the file.
2. `grep` selects matching lines.
3. `wc -l` counts the matching lines.

**Important:** A pipe normally connects stdout to stdin. It does not automatically send stderr through the pipe.

---

## 6. `tee` – Display and Save Output

**Purpose:** Reads data from stdin, displays it on stdout, and saves a copy to a file.

**Syntax:**

```bash
command | tee filename
```

Example:

```bash
echo "Learning Linux I/O" | tee notes.txt
```

Output:

```text
Learning Linux I/O
```

The same text is also saved in `notes.txt`.

### Working Principle

1. A command generates output.
2. The pipe sends that output to `tee`.
3. `tee` writes the data to the specified file.
4. It also forwards the data to stdout.
5. The terminal displays the forwarded output.

### Append Instead of Overwrite

```bash
echo "Another line" | tee -a notes.txt
```

The `-a` option appends content rather than overwriting the file.

### Multiple Files

```bash
echo "Linux" | tee file1.txt file2.txt
```

The same content is written to both files and displayed in the terminal.

---

## 7. `/dev/null` – Discard Output

**Purpose:** `/dev/null` is a special device that discards any data written to it.

It is commonly called the Linux null device.

Example:

```bash
echo "Hello Linux" > /dev/null
```

Nothing appears in the terminal.

**Working Principle:**

- The shell redirects stdout to `/dev/null`.
- The command writes its output.
- The null device discards the data.
- No output is displayed or stored.

### Discard Error Messages

```bash
ls /wrong_directory 2> /dev/null
```

The error message is discarded.

### Discard Both Output and Errors

```bash
ls /home /wrong_directory > /dev/null 2>&1
```

Both stdout and stderr are discarded.

**Important:** `/dev/null` is not a normal file. It is a special device provided by the operating system.

---

## 8. Command Substitution `$()` – Use Command Output as Data

**Purpose:** Allows the output of one command to be used inside another command or variable assignment.

**Syntax:**

```bash
$(command)
```

Example:

```bash
current_dir=$(pwd)
echo "$current_dir"
```

Possible output:

```text
/home/tingtong
```

**Working Principle:**

1. The shell executes the command inside `$()`.
2. It captures the command's stdout.
3. It removes trailing newline characters.
4. It replaces `$()` with the captured result.
5. The outer command receives the expanded value.

Another example:

```bash
username=$(whoami)
echo "Current user: $username"
```

Output:

```text
Current user: tingtong
```

---

## 9. `read` – Receive User Input

**Purpose:** Reads input from standard input and stores it in a shell variable.

**Syntax:**

```bash
read variable_name
```

Example:

```bash
read name
```

Type:

```text
Mahfuz
```

Then:

```bash
echo "$name"
```

Output:

```text
Mahfuz
```

### Working Principle

1. The shell executes the `read` built-in.
2. It waits for input from stdin.
3. The user types information and presses Enter.
4. The input is stored in the specified variable.

### Using a Prompt

```bash
read -p "Enter your name: " name
echo "Hello, $name"
```

Example output:

```text
Enter your name: Mahfuz
Hello, Mahfuz
```

### Reading Multiple Values

```bash
read first_name last_name
```

Input:

```text
Mahfuz Ahmed
```

Display:

```bash
echo "$first_name"
echo "$last_name"
```

Output:

```text
Mahfuz
Ahmed
```

### Useful `read` Options

| Option | Purpose |
|---|---|
| `-p` | Displays a prompt |
| `-r` | Prevents backslash interpretation |
| `-s` | Hides typed input |
| `-t` | Sets an input timeout |
| `-n` | Reads a specified number of characters |

Example of hidden input:

```bash
read -s -p "Enter password: " password
echo
echo "Password received."
```

The typed input is not displayed on the terminal.

---

## 10. `printf` – Formatted Output

**Purpose:** Displays formatted text and values.

Unlike `echo`, `printf` provides more control over output formatting.

**Syntax:**

```bash
printf "format" arguments
```

### Example 1: Basic Output

```bash
printf "Hello Linux\n"
```

Output:

```text
Hello Linux
```

### Example 2: Variables

```bash
name="Mahfuz"
printf "Hello, %s\n" "$name"
```

Output:

```text
Hello, Mahfuz
```

### Example 3: Numbers

```bash
age=22
printf "Age: %d\n" "$age"
```

Output:

```text
Age: 22
```

### Common Format Specifiers

| Specifier | Meaning |
|---|---|
| `%s` | String |
| `%d` | Integer |
| `%f` | Floating-point number |
| `%c` | Character |
| `%%` | Percent sign |
| `\n` | New line |
| `\t` | Tab |

### Example 4: Formatted Table

```bash
printf "%-15s %s\n" "Name" "Course"
printf "%-15s %s\n" "Mahfuz" "Linux"
printf "%-15s %s\n" "Ahmed" "Python"
```

Output:

```text
Name            Course
Mahfuz          Linux
Ahmed           Python
```

---

## 11. `wc` – Count Lines, Words, and Characters

**Purpose:** Counts lines, words, bytes, and characters in input or files.

**Syntax:**

```bash
wc [options] filename
```

Example:

```bash
wc notes.txt
```

Possible output:

```text
3  9  52 notes.txt
```

The numbers represent:

1. Number of lines.
2. Number of words.
3. Number of bytes.

### Useful Options

```bash
wc -l notes.txt
```

Counts lines.

```bash
wc -w notes.txt
```

Counts words.

```bash
wc -c notes.txt
```

Counts bytes.

```bash
wc -m notes.txt
```

Counts characters.

### Working with Pipes

```bash
cat notes.txt | wc -l
```

Counts the number of lines received through stdin.

---

## 12. `sort` – Sort Input Data

**Purpose:** Sorts lines of text alphabetically or numerically.

**Syntax:**

```bash
sort filename
```

Example:

Suppose `names.txt` contains:

```text
Zara
Mahfuz
Ahmed
```

Execute:

```bash
sort names.txt
```

Output:

```text
Ahmed
Mahfuz
Zara
```

### Useful Options

```bash
sort -r names.txt
```

Sorts in reverse order.

```bash
sort -n numbers.txt
```

Sorts numbers numerically.

```bash
sort -u names.txt
```

Sorts and removes duplicate lines.

### Working with Pipes

```bash
cat names.txt | sort
```

The output of `cat` becomes the input of `sort`.

---

## 13. `uniq` – Remove Consecutive Duplicate Lines

**Purpose:** Filters or counts repeated adjacent lines.

Example:

Suppose `names.txt` contains:

```text
Ahmed
Ahmed
Mahfuz
Mahfuz
Zara
```

Execute:

```bash
uniq names.txt
```

Output:

```text
Ahmed
Mahfuz
Zara
```

**Working Principle:**

- Reads input line by line.
- Compares each line with the previous line.
- Removes consecutive duplicate lines.

**Important:** `uniq` only removes adjacent duplicates.

To remove duplicates regardless of their original positions:

```bash
sort names.txt | uniq
```

Count repeated lines:

```bash
sort names.txt | uniq -c
```

---

## 14. Combining Input and Output Operations

Linux allows multiple I/O operations to be combined.

### Example 1: Save Filtered Results

```bash
grep "Linux" notes.txt > results.txt
```

Searches for Linux and saves matching lines in `results.txt`.

### Example 2: Append Filtered Results

```bash
grep "Python" notes.txt >> results.txt
```

Adds matching lines to the end of `results.txt`.

### Example 3: Separate Normal and Error Output

```bash
ls /home /wrong_directory > output.txt 2> error.txt
```

Normal output is stored in `output.txt`, and error messages are stored in `error.txt`.

### Example 4: Process and Save Data

```bash
cat notes.txt | sort | uniq | tee sorted.txt
```

Processing sequence:

1. `cat` reads the file.
2. `sort` sorts the lines.
3. `uniq` removes consecutive duplicates.
4. `tee` displays and saves the result.

### Example 5: Count Matching Lines

```bash
grep "Linux" notes.txt | wc -l
```

Counts the number of lines containing Linux.

---

## 15. Understanding Redirection Operators

| Operator | Meaning | Example |
|---|---|---|
| `>` | Redirect stdout and overwrite | `echo hi > file.txt` |
| `>>` | Redirect stdout and append | `echo hi >> file.txt` |
| `<` | Read from a file | `cat < file.txt` |
| `2>` | Redirect stderr | `command 2> error.txt` |
| `2>>` | Append stderr | `command 2>> error.txt` |
| `&>` | Redirect stdout and stderr | `command &> output.txt` |
| `2>&1` | Send stderr to stdout's current destination | `command > out.txt 2>&1` |
| `<<` | Here document | `cat << EOF` |
| `<<<` | Here string | `grep Linux <<< "Hello Linux"` |
| `|` | Connect stdout to stdin | `cat file.txt \| grep Linux` |

---

## 16. Important Differences

### `>` vs `>>`

- `>` replaces existing file contents.
- `>>` adds new content without removing existing data.

### `stdout` vs `stderr`

- stdout carries normal program results.
- stderr carries diagnostic and error messages.

### `|` vs `>`

- `|` sends command output to another command.
- `>` sends command output to a file.

### `tee` vs `>`

- `tee` saves output and displays it.
- `>` redirects output to a file instead of displaying it.

### `read` vs `cat`

- `read` receives input and stores it in shell variables.
- `cat` reads and displays or combines file contents.

---

## 17. Practical Exercise: Linux I/O

Create a working directory:

```bash
mkdir -p ~/Linux/io-practice
cd ~/Linux/io-practice
```

### Step 1: Create a File

```bash
touch notes.txt
```

### Step 2: Write Data

```bash
echo "Linux is an operating system kernel." > notes.txt
echo "Linux supports input and output." >> notes.txt
echo "I am learning Linux commands." >> notes.txt
```

### Step 3: Display the File

```bash
cat notes.txt
```

### Step 4: Search for Text

```bash
grep "Linux" notes.txt
```

### Step 5: Count Lines and Words

```bash
wc -l notes.txt
wc -w notes.txt
```

### Step 6: Sort the Content

```bash
sort notes.txt
```

### Step 7: Save Sorted Content

```bash
sort notes.txt > sorted.txt
```

### Step 8: Display and Save at the Same Time

```bash
cat notes.txt | tee backup.txt
```

### Step 9: Take User Input

```bash
read -p "Enter your name: " name
echo "Welcome, $name"
```

### Step 10: Redirect Errors

```bash
ls /wrong_directory 2> errors.txt
cat errors.txt
```

### Step 11: Combine Commands

```bash
cat notes.txt | grep "Linux" | wc -l
```

This counts the number of lines containing Linux.

---

## 18. Key Concepts Learned

1. **Input and Output:** Understanding how programs receive and produce data.
2. **Standard Streams:** Understanding stdin, stdout, and stderr.
3. **File Descriptors:** Understanding 0, 1, and 2.
4. **Output Redirection:** Sending output to files using `>` and `>>`.
5. **Error Redirection:** Separating error messages using `2>` and `2>>`.
6. **Input Redirection:** Reading data from files using `<`.
7. **Here Documents:** Providing multiple lines of input using `<<`.
8. **Here Strings:** Providing single-string input using `<<<`.
9. **Pipes:** Connecting multiple commands using `|`.
10. **tee:** Displaying and saving output simultaneously.
11. **Null Device:** Discarding unwanted output using `/dev/null`.
12. **Command Substitution:** Using command results with `$()`.
13. **User Input:** Receiving information using `read`.
14. **Formatted Output:** Producing structured output using `printf`.
15. **Text Processing:** Counting, sorting, and filtering data using `wc`, `sort`, and `uniq`.

**Conclusion:** Linux I/O provides a flexible communication system between programs, files, and users. Understanding standard streams, redirection, pipes, and text-processing commands is essential for shell scripting, automation, troubleshooting, and system administration.