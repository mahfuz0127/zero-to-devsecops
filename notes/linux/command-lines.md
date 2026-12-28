# The Linux Command Line

## 1. What is the Command Line?

The command line is a text-based interface that allows users to communicate with the operating system by typing commands.

In Linux, we use a **shell** (such as Bash or Zsh) to interpret commands and execute them.

### How does it work?

1. The user types a command in the terminal.
2. The shell reads and interprets the command.
3. The shell executes the command or performs the requested operation.
4. The result is displayed in the terminal.

---

## 2. Basic Linux Commands

### 2.1 `echo` – Display Text

**Purpose:** Displays text, variables, or messages in the terminal.

**Syntax:**
```bash
echo [text]
```

**Example:**
```bash
echo "Hello Linux"
```

**Output:**
```text
Hello Linux
```

**Working Principle:**

- The shell receives the `echo` command.
- It processes the text provided as an argument.
- It prints the text to standard output (usually the terminal).

Another example:
```bash
echo $HOME
```
This displays the value of the `HOME` environment variable, which usually contains the user's home directory.

---

### 2.2 `expr` – Evaluate Expressions

**Purpose:** Performs simple arithmetic and string operations.

**Syntax:**
```bash
expr expression
```

**Example:**
```bash
expr 10 + 5
```

**Output:**
```text
15
```

**Working Principle:**

- The shell passes the expression to the `expr` utility.
- `expr` evaluates the expression.
- The calculated result is printed to the terminal.

**More Examples:**
```bash
expr 10 - 5
expr 10 \* 5
expr 20 / 4
```

**Output:**
```text
5
50
5
```

Note: Spaces are required between the operands and operators. The multiplication operator must be escaped as `\*` to prevent shell expansion.

---

### 2.3 `whoami` – Display Current User

**Purpose:** Displays the username of the currently logged-in user.

**Syntax:**
```bash
whoami
```

**Example:**
```bash
whoami
```

**Output:**
```text
tingtong
```

**Working Principle:**

- The shell executes the `whoami` utility.
- The utility identifies the effective user ID of the current process.
- It finds the corresponding username.
- The username is displayed in the terminal.

---

### 2.4 `name=__` – Assign a Variable

**Purpose:** Creates a shell variable and stores a value in it.

**Syntax:**
```bash
variable_name=value
```

**Example:**
```bash
name="Mahfuz"
```

**Working Principle:**

- The shell identifies `name` as a variable.
- It assigns the string `Mahfuz` to that variable.
- The value is stored in the current shell session.
- No output is displayed because variable assignment does not print anything by default.

**Important Rules:**

- Do not put spaces around `=`.
- Variable names are case-sensitive.
- Quotes are useful when the value contains spaces.

Correct:
```bash
name="Mahfuz"
```

Incorrect:
```bash
name = "Mahfuz"
```

---

### 2.5 `$name` – Access a Variable

**Purpose:** Retrieves the value stored in a shell variable.

**Syntax:**
```bash
$variable_name
```

**Example:**
```bash
name="Mahfuz"
echo $name
```

**Output:**
```text
Mahfuz
```

**Working Principle:**

- The shell sees the `$` symbol before the variable name.
- It performs variable expansion.
- `$name` is replaced with the stored value.
- The `echo` command displays that value.

**Another Example:**
```bash
name="Linux"
echo "I am learning $name"
```

**Output:**
```text
I am learning Linux
```

**Related Commands:**

```bash
unset name
```

`unset` removes the variable from the current shell session.

```bash
echo $name
```

If the variable is unset, this normally produces an empty line.

---

### 2.6 `history` – View Previous Commands

**Purpose:** Displays a list of previously executed commands in the current shell's history.

**Syntax:**
```bash
history
```

**Example:**
```bash
history
```

**Output:**
```text
2001  pwd
2002  ls
2003  whoami
2004  echo "Hello Linux"
2005  history
```

**Working Principle:**

- The shell maintains a command history.
- When a command is entered, it can be stored in the history list.
- The `history` command retrieves and displays the stored commands.
- Each command is displayed with a history number.

**Useful Examples:**

Display the last 10 commands:
```bash
history 10
```

Execute a command using its history number:
```bash
!2003
```

Search previous commands:
```bash
history | grep echo
```

---

### 2.7 `clear` – Clear the Terminal Screen

**Purpose:** Clears the visible terminal screen.

**Syntax:**
```bash
clear
```

**Example:**
```bash
clear
```

**Working Principle:**

- The shell executes the `clear` utility.
- The utility sends terminal control sequences.
- The terminal clears its visible display.
- The previous commands are generally still available in the command history.

**Important:** `clear` does not delete files, remove command history, or undo previous commands.

---

### 2.8 `pwd` – Print Working Directory

**Purpose:** Displays the absolute path of the current working directory.

**Syntax:**
```bash
pwd
```

**Example:**
```bash
pwd
```

**Output:**
```text
/home/tingtong
```

**Working Principle:**

- The shell executes the `pwd` utility.
- It identifies the current working directory.
- It prints the directory's absolute path to the terminal.

**Another Example:**

If the current directory is Downloads:
```bash
cd Downloads
pwd
```

**Output:**
```text
/home/tingtong/Downloads
```

---

## 3. Practical Example: Combining Commands

The following example combines several commands learned in this lesson.

```bash
whoami

name="Mahfuz"

echo "Hello, $name"

echo "Your current directory is:"
pwd

expr 10 + 20

history 5
```

**Expected Output (example):**
```text
tingtong
Hello, Mahfuz
Your current directory is:
/home/tingtong
30
```

The final `history` output will depend on the commands previously executed.

---

## 4. Quick Command Reference

| Command | Purpose |
|---|---|
| `echo` | Displays text or variable values |
| `expr` | Evaluates arithmetic and string expressions |
| `whoami` | Displays the current effective username |
| `name="value"` | Assigns a value to a variable |
| `$name` | Accesses a variable's value |
| `history` | Displays previous commands |
| `clear` | Clears the visible terminal screen |
| `pwd` | Displays the current working directory |

---

## 5. Key Concepts Learned

1. **Command execution:** How the shell interprets and executes commands.
2. **Output:** How `echo` displays information in the terminal.
3. **Arithmetic:** How `expr` evaluates mathematical expressions.
4. **User identification:** How `whoami` identifies the current user.
5. **Variables:** How to create, store, access, and remove shell variables.
6. **Command history:** How to review previously executed commands.
7. **Terminal management:** How to clear the terminal screen.
8. **Directory location:** How to identify the current working directory.

**Conclusion:** These commands introduce the fundamentals of Linux command-line interaction, shell variables, basic calculations, and terminal navigation. They provide a foundation for learning more advanced Linux commands and shell scripting.