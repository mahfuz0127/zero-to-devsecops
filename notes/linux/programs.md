# Linux Programs and Environment Variables

## 1. What is a Program in Linux?

A program is a set of instructions that tells a computer how to perform a particular task.

In Linux, programs can be executed through the terminal using commands.

Examples include:
- `ls` – Lists files and directories.
- `pwd` – Displays the current directory.
- `python` – Starts the Python interpreter.
- `bash` – Starts the Bash shell.

When a user enters a command, the shell determines how to execute it.

### How does Linux execute a program?

1. The user enters a command in the terminal.
2. The shell interprets the command.
3. If the command contains a path, the shell attempts to execute the program at that location.
4. Otherwise, the shell searches directories listed in the `PATH` environment variable (for external commands).
5. The operating system loads and executes the program.
6. The program produces output or performs an operation.

**Important:** Some commands, such as `cd`, `export`, and `unset`, are shell built-ins. They are executed directly by the shell rather than searched for as external programs.

---

## 2. `which` – Find the Location of a Program

**Purpose:** Finds the executable location of a command by searching directories listed in the `PATH` environment variable.

**Syntax:**
```bash
which command_name
```

**Example:**
```bash
which python
```

**Possible Output:**
```text
/usr/bin/python
```

This means the Python executable was found at `/usr/bin/python`.

### Working Principle

1. The shell executes the `which` utility.
2. `which` checks the directories listed in the `PATH` variable.
3. It searches for an executable with the specified name.
4. If found, it displays the executable's path.
5. If not found, it generally produces no path and returns a non-zero exit status.

### More Examples

Find the location of Bash:
```bash
which bash
```

Find the location of the `ls` command:
```bash
which ls
```

Find the location of Python:
```bash
which python
```

**Important:** `which` is not a complete way to identify every command because it primarily searches for executables in `PATH`. It does not reliably identify shell aliases and built-ins. The shell's `type` command is useful for that:

```bash
type cd
type ls
type python
```

---

## 3. `./program.sh` – Execute a Program from the Current Directory

**Purpose:** Runs a shell script located in the current working directory.

**Syntax:**
```bash
./program.sh
```

### Understanding `.` and `/`

- `.` represents the current working directory.
- `/` separates directory names in a path.
- `./program.sh` means the file named `program.sh` inside the current directory.

### Example

First, create a shell script:

```bash
touch program.sh
```

Open it using a text editor and write:

```bash
#!/bin/bash

echo "Hello Linux!"
echo "This is my first shell program."
```

Save the file.

### Step 1: Give Execution Permission

```bash
chmod +x program.sh
```

The `chmod` command changes file permissions, and `+x` adds execute permission.

### Step 2: Execute the Program

```bash
./program.sh
```

**Output:**
```text
Hello Linux!
This is my first shell program.
```

### Working Principle

1. The shell receives `./program.sh`.
2. It interprets the relative path.
3. The operating system checks whether the file exists and can be executed.
4. The operating system reads the script's interpreter directive (`#!/bin/bash`).
5. Bash interprets the script.
6. Each instruction is executed sequentially.
7. The output is displayed in the terminal.

### Why Do We Use `./`?

Linux does not normally search the current directory automatically when looking for commands.

For security reasons, the current directory is generally not included in `PATH`.

Therefore:

```bash
program.sh
```

May return:
```text
command not found
```

But:

```bash
./program.sh
```

Explicitly tells Linux to execute the program from the current directory.

**Alternative:**

You can also execute a Bash script without adding execute permission by explicitly invoking Bash:

```bash
bash program.sh
```

---

## 4. `$PATH` – Environment Variable for Program Locations

**Purpose:** `PATH` is an environment variable containing a list of directories where the shell searches for executable programs.

When you enter a command such as `python`, the shell searches the directories listed in `PATH` to locate the executable.

### Example

Display the current PATH:

```bash
echo $PATH
```

**Possible Output:**
```text
/home/tingtong/.local/bin:/usr/local/bin:/usr/bin:/bin
```

The colon (`:`) separates individual directory paths.

### Understanding the Output

For example:

```text
/home/tingtong/.local/bin
/usr/local/bin
/usr/bin
/bin
```

These are the directories that the shell searches, in order, when looking for an external executable.

### Working Principle

1. The user enters a command.
2. The shell checks whether it is a built-in, function, alias, or another command type.
3. For an external command without a path, the shell searches directories listed in `PATH`.
4. It checks the directories in order.
5. When it finds a suitable executable, it attempts to execute it.
6. If no suitable executable is found, the shell reports that the command cannot be found.

### Example: Finding Python

```bash
which python
```

Possible output:

```text
/usr/bin/python
```

This indicates that the Python executable is available in `/usr/bin`, which is one of the directories in `PATH`.

### Important Points

- `PATH` is case-sensitive.
- Directory paths are separated by colons (`:`).
- The order of directories matters.
- The first matching executable found is normally used.
- Adding a directory to `PATH` makes its executables easier to run without typing their full paths.

---

## 5. `export` – Make Variables Available to Child Processes

**Purpose:** Creates an environment variable or marks an existing shell variable for export.

An exported variable is passed through the environment to child processes started by the shell.

### Syntax

```bash
export variable_name=value
```

### Example 1: Export a Variable

```bash
export name="Mahfuz"
```

Display the variable:

```bash
echo $name
```

**Output:**
```text
Mahfuz
```

### Working Principle

1. The shell receives the `export` command.
2. It creates the variable or updates its value.
3. It marks the variable for export.
4. When the shell starts a child process, the variable is included in that process's environment.
5. The child process can access the variable.

### Example 2: Normal Variable vs Exported Variable

Create a normal shell variable:

```bash
name="Mahfuz"
```

Now start another Bash process:

```bash
bash -c 'echo "$name"'
```

Normally, no value is displayed because the variable was not exported.

Now export it:

```bash
export name
```

Start another Bash process:

```bash
bash -c 'echo "$name"'
```

**Output:**
```text
Mahfuz
```

This happens because the exported variable is inherited by the child Bash process.

### Example 3: Export a Custom Directory to PATH

Suppose you have a directory named `scripts` inside your home directory.

You can add it to PATH:

```bash
export PATH="$HOME/scripts:$PATH"
```

Now the shell will also search:

```text
/home/tingtong/scripts
```

When you execute a program stored in that directory, you can run it by its filename without specifying `./` or the full path.

**Important:** This change normally lasts only for the current shell session and its child processes. To make it persistent, you can add the export command to your shell configuration file, such as `~/.zshrc` for Zsh or `~/.bashrc` for Bash.

---

## 6. `unset` – Remove a Shell Variable

**Purpose:** Removes a shell variable or function from the current shell environment.

**Syntax:**

```bash
unset variable_name
```

### Example

Create a variable:

```bash
name="Mahfuz"
```

Display its value:

```bash
echo $name
```

**Output:**
```text
Mahfuz
```

Remove the variable:

```bash
unset name
```

Check the variable again:

```bash
echo $name
```

**Output:**

An empty line because the variable no longer exists.

### Working Principle

1. The shell receives the `unset` command.
2. It identifies the specified variable.
3. It removes the variable from the current shell.
4. Future references to that variable normally produce an empty value unless it is defined again.

### Example with an Exported Variable

```bash
export username="Mahfuz"

echo $username
```

Output:

```text
Mahfuz
```

Remove the variable:

```bash
unset username

echo $username
```

Output:

```text

```

**Important:** `unset` removes the variable from the current shell. It does not automatically remove copies already inherited by existing child processes.

---

## 7. Understanding the Difference Between Shell Variables and Environment Variables

Linux shells work with both ordinary shell variables and environment variables.

| Feature | Shell Variable | Environment Variable |
|---|---|---|
| Created using | `name="Mahfuz"` | `export name="Mahfuz"` |
| Available in current shell | Yes | Yes |
| Passed to child processes | No, by default | Yes |
| Removed using | `unset name` | `unset name` |
| Example | `name="Linux"` | `export name="Linux"` |

### Practical Comparison

**Normal variable:**

```bash
name="Linux"
echo $name
```

Output:

```text
Linux
```

Child process:

```bash
bash -c 'echo "$name"'
```

Normally produces an empty line.

**Exported variable:**

```bash
export name="Linux"
echo $name
```

Output:

```text
Linux
```

Child process:

```bash
bash -c 'echo "$name"'
```

Output:

```text
Linux
```

---

## 8. Practical Exercise: Working with Programs and PATH

Let's combine everything learned in this lesson.

### Step 1: Check the Current User

```bash
whoami
```

### Step 2: Display the PATH Variable

```bash
echo $PATH
```

### Step 3: Find the Location of Bash

```bash
which bash
```

### Step 4: Create a Program Directory

```bash
mkdir -p ~/scripts
cd ~/scripts
```

### Step 5: Create a Shell Program

```bash
touch program.sh
```

Add the following content:

```bash
#!/bin/bash

echo "Welcome to Linux!"
echo "Current user: $USER"
echo "Home directory: $HOME"
echo "Current directory: $PWD"
```

### Step 6: Add Execution Permission

```bash
chmod +x program.sh
```

### Step 7: Execute the Program

```bash
./program.sh
```

**Expected Output:**

```text
Welcome to Linux!
Current user: tingtong
Home directory: /home/tingtong
Current directory: /home/tingtong/scripts
```

### Step 8: Add the Program Directory to PATH

```bash
export PATH="$HOME/scripts:$PATH"
```

### Step 9: Execute Without `./`

```bash
program.sh
```

The shell can now locate the program through PATH.

### Step 10: Remove a Variable

```bash
export myname="Mahfuz"

echo $myname

unset myname

echo $myname
```

The first `echo` displays `Mahfuz`. The second displays an empty line.

---

## 9. Quick Command Reference

| Command | Purpose |
|---|---|
| `which` | Finds an executable using PATH |
| `./program.sh` | Executes a program from the current directory |
| `export` | Exports a variable to child processes |
| `unset` | Removes a shell variable or function |
| `$PATH` | Contains directories searched for executables |
| `echo $PATH` | Displays the PATH variable |
| `type` | Identifies how the shell interprets a command |

---

## 10. Key Concepts Learned

1. **Programs:** Understanding how Linux executes programs.
2. **Executable paths:** Understanding how programs are located and executed.
3. **`which`:** Finding executable locations.
4. **Relative execution:** Running a program using `./program.sh`.
5. **PATH:** Understanding how Linux searches for executable programs.
6. **Environment variables:** Understanding variables shared with child processes.
7. **Export:** Making shell variables available to child processes.
8. **Unset:** Removing variables from the current shell.
9. **Shell execution:** Understanding how commands and scripts are interpreted.

**Conclusion:** Linux uses executable paths and environment variables to locate and execute programs. Understanding `which`, `PATH`, `export`, and `unset` provides a foundation for shell scripting, program execution, and Linux environment configuration.