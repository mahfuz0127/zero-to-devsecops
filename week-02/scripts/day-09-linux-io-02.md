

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