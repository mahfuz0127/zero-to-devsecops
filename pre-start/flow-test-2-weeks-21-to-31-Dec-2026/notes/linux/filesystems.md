# Linux Filesystem

## 1. What is a Linux Filesystem?

A Linux filesystem is the structure used by the operating system to organize, store, manage, and access files and directories.

Unlike Windows, which commonly uses drive letters such as `C:` and `D:`, Linux organizes everything under a single directory called the **root directory (`/`)**.

All files, directories, devices, and mounted storage locations are organized under this root directory.

### How does it work?

1. The filesystem starts from the root directory (`/`).
2. Directories contain files and other directories.
3. Each file and directory has a path that identifies its location.
4. Linux uses these paths to locate and access data.
5. The filesystem manages how data is stored and retrieved from storage devices.

---

## 2. Understanding Root and Home Directories

### 2.1 Root Directory (`/`)

The root directory is the starting point of the entire Linux filesystem.

Every directory in Linux exists under `/`, either directly or indirectly.

**Example:**
```bash
/
```

Some important directories under root:

| Directory | Purpose |
|---|---|
| `/home` | Contains users' personal directories |
| `/root` | Home directory of the root administrator |
| `/bin` | Essential user command binaries |
| `/etc` | System configuration files |
| `/var` | Variable data such as logs and caches |
| `/usr` | User applications, libraries, and utilities |
| `/tmp` | Temporary files |
| `/dev` | Device files |
| `/proc` | Virtual filesystem containing process and kernel information |
| `/boot` | Bootloader and kernel-related files |
| `/mnt` | Temporary mount point for filesystems |
| `/media` | Commonly used for removable media mount points |

**Important:** `/` and `/root` are different directories.

### 2.2 Home Directory (`/home`)

The `/home` directory contains the personal directories of regular users.

Each user normally has a separate directory.

**Example:**
```text
/
└── home/
    ├── tingtong/
    │   ├── Desktop/
    │   ├── Documents/
    │   ├── Downloads/
    │   ├── Music/
    │   ├── Pictures/
    │   └── Videos/
    └── another_user/
```

For example, the home directory of a user named `tingtong` is:

```bash
/home/tingtong
```

### 2.3 Difference Between `/`, `/home`, and `~`

| Symbol | Meaning |
|---|---|
| `/` | Root of the entire filesystem |
| `/home` | Directory containing regular users' home directories |
| `/home/tingtong` | A particular user's home directory |
| `~` | Shortcut representing the current user's home directory |
| `.` | Current directory |
| `..` | Parent directory |

**Examples:**
```bash
cd /
pwd
```

Output:
```text
/
```

```bash
cd ~
pwd
```

Output:
```text
/home/tingtong
```

---

## 3. Understanding File Paths

A path specifies the location of a file or directory.

Linux uses two main types of paths.

### 3.1 Absolute Path

An absolute path starts from the root directory `/`.

Example:
```bash
/home/tingtong/Documents/notes.txt
```

It identifies the file's location regardless of the current working directory.

### 3.2 Relative Path

A relative path starts from the current working directory.

Example:

If the current directory is `/home/tingtong`:

```bash
cd Documents
```

The resulting location is:

```text
/home/tingtong/Documents
```

---

## 4. Navigating the Filesystem

### 4.1 `ls` – List Files and Directories

**Purpose:** Displays files and directories inside a specified location.

**Syntax:**
```bash
ls [options] [directory]
```

**Example:**
```bash
ls
```

Displays the contents of the current directory.

**Working Principle:**

1. The shell executes the `ls` utility.
2. `ls` reads the directory entries.
3. It retrieves their names and optionally additional information.
4. It displays the results in the terminal.

**Useful Options:**

```bash
ls -l
```
Displays files in long format, including permissions, ownership, size, and modification time.

```bash
ls -a
```
Displays hidden files and directories.

```bash
ls -lh
```
Displays file sizes in human-readable format.

```bash
ls /home/tingtong/Downloads
```
Lists the contents of a specific directory.

### 4.2 `cd` – Change Directory

**Purpose:** Changes the current working directory.

**Syntax:**
```bash
cd [directory]
```

**Examples:**

Go to Documents:
```bash
cd Documents
```

Go to the home directory:
```bash
cd ~
```

Go to the root directory:
```bash
cd /
```

Go to the parent directory:
```bash
cd ..
```

Go to the previous working directory:
```bash
cd -
```

**Working Principle:**

- The shell receives the `cd` command.
- It resolves the specified directory path.
- It changes the current working directory of the shell process.
- Future relative paths are interpreted from the new location.

**Important:** `cd` is a shell built-in command because changing the directory inside a separate child process would not change the parent shell's working directory.

---

## 5. Reading File Contents

### 5.1 `cat` – Display File Contents

**Purpose:** Displays the contents of a file in the terminal.

**Syntax:**
```bash
cat [filename]
```

**Example:**
```bash
cat notes.txt
```

**Output:**
```text
Hello Linux
I am learning the filesystem.
```

**Working Principle:**

1. `cat` opens the specified file for reading.
2. It reads the file's contents.
3. It sends the contents to standard output.
4. The terminal displays the text.

**Other Examples:**

Display multiple files:
```bash
cat file1.txt file2.txt
```

Combine files into another file:
```bash
cat file1.txt file2.txt > combined.txt
```

### 5.2 `bat` – Enhanced File Viewer

**Purpose:** Displays file contents with syntax highlighting, line numbers, and other visual improvements.

`bat` is an enhanced alternative to `cat`. It is an additional program, not a standard shell built-in.

**Syntax:**
```bash
bat [filename]
```

**Example:**
```bash
bat notes.py
```

**Working Principle:**

- `bat` reads the specified file.
- It identifies the file type or programming language.
- It applies syntax highlighting when supported.
- It displays the content with line numbers and formatting.

**Useful Examples:**
```bash
bat --style=plain notes.txt
bat -n notes.txt
```

Note: On some systems, the executable is named `batcat` instead of `bat`.

### 5.3 `head` – Display the Beginning of a File

**Purpose:** Displays the first lines of a file.

**Syntax:**
```bash
head [options] filename
```

**Example:**
```bash
head notes.txt
```

By default, it displays the first 10 lines.

**Working Principle:**

- Opens the file for reading.
- Reads lines from the beginning.
- Stops after the requested number of lines.
- Displays those lines.

**Example with `-n`:**
```bash
head -n 5 notes.txt
```

Displays the first 5 lines.

### 5.4 `tail` – Display the End of a File

**Purpose:** Displays the last lines of a file.

**Syntax:**
```bash
tail [options] filename
```

**Example:**
```bash
tail notes.txt
```

By default, it displays the last 10 lines.

**Working Principle:**

- Opens the specified file.
- Identifies the ending portion.
- Displays the requested number of final lines.

**Examples:**
```bash
tail -n 5 notes.txt
```

Displays the last 5 lines.

```bash
tail -f /var/log/system.log
```

Continuously displays new data added to a file. The example log path may differ depending on the system.

### 5.5 `-n` – Specify the Number of Lines

**Purpose:** Controls how many lines `head` or `tail` displays.

`-n` is an option, not an independent command.

**Examples:**

```bash
head -n 3 notes.txt
```
Displays the first 3 lines.

```bash
tail -n 3 notes.txt
```
Displays the last 3 lines.

### 5.6 `more` – Read Files Page by Page

**Purpose:** Displays file contents one screen at a time.

**Syntax:**
```bash
more filename
```

**Example:**
```bash
more notes.txt
```

**Working Principle:**

- Opens the file.
- Displays enough content to fill the terminal screen.
- Waits for the user to request more content.
- Displays subsequent pages as needed.

**Useful Keys:**

| Key | Action |
|---|---|
| Space | Next page |
| Enter | Next line |
| q | Quit |

### 5.7 `less` – Advanced File Viewer

**Purpose:** Reads large files page by page with flexible navigation.

**Syntax:**
```bash
less filename
```

**Example:**
```bash
less notes.txt
```

**Working Principle:**

- Opens the file for reading.
- Displays a portion of the content.
- Allows navigation forward and backward.
- Supports searching inside the file.

**Useful Keys:**

| Key | Action |
|---|---|
| Space | Move forward one page |
| b | Move backward one page |
| ↑ / ↓ | Move one line |
| /word | Search for a word |
| n | Next search result |
| N | Previous search result |
| g | Go to the beginning |
| G | Go to the end |
| q | Quit |

**Difference between `more` and `less`:**

`more` mainly provides forward page navigation, while `less` offers more flexible navigation, searching, and backward movement.

---

## 6. Tab Completion

### `Tab` – Automatic Command and Path Completion

**Purpose:** Automatically completes command names, filenames, and directory paths.

Tab is a keyboard feature provided by the shell, not a Linux command.

**Example:**

Suppose a directory contains:

```text
Documents/
Downloads/
Desktop/
```

Type:
```bash
cd Doc
```

Press `Tab`.

The shell may complete it to:
```bash
cd Documents/
```

**Working Principle:**

1. The user types part of a command or path.
2. The user presses the Tab key.
3. The shell checks available matching commands or paths.
4. If there is one match, it completes the text.
5. If multiple matches exist, pressing Tab again may display the available choices.

**Benefits:**

- Saves typing time.
- Reduces spelling mistakes.
- Makes navigation easier.
- Helps discover filenames and directories.

---

## 7. Creating Files and Directories

### 7.1 `touch` – Create an Empty File

**Purpose:** Creates a new empty file if it does not exist. If it already exists, it normally updates its access and modification timestamps.

**Syntax:**
```bash
touch filename
```

**Example:**
```bash
touch notes.txt
```

**Working Principle:**

- Checks whether the specified file exists.
- If it does not exist, creates an empty file.
- If it exists, updates its timestamps by default.

**More Examples:**
```bash
touch file1.txt file2.txt file3.txt
```

Creates three empty files.

### 7.2 `mkdir` – Create a Directory

**Purpose:** Creates a new directory.

**Syntax:**
```bash
mkdir [options] directory_name
```

**Example:**
```bash
mkdir Linux
```

**Working Principle:**

- Receives the directory name.
- Requests the filesystem to create a new directory entry.
- Creates the directory if the parent exists and permissions allow it.

**Useful Options:**

Create multiple directories:
```bash
mkdir Linux Python Networking
```

Create nested directories:
```bash
mkdir -p Linux/Commands/Basic
```

The `-p` option creates missing parent directories as needed.

---

## 8. Moving, Renaming, and Deleting Files

### 8.1 `mv` – Move or Rename Files

**Purpose:** Moves files and directories from one location to another or renames them.

**Syntax:**
```bash
mv source destination
```

**Example 1: Rename a file**
```bash
mv old.txt new.txt
```

Changes the filename from `old.txt` to `new.txt`.

**Example 2: Move a file**
```bash
mv notes.txt Documents/
```

Moves `notes.txt` into the Documents directory.

**Example 3: Move a directory**
```bash
mv Linux Documents/
```

Moves the Linux directory into Documents.

**Working Principle:**

- Identifies the source and destination.
- Checks permissions and destination conditions.
- Performs a filesystem rename or move operation.
- When moving across filesystems, it may copy the data and then remove the original.

### 8.2 `rm` – Remove Files

**Purpose:** Deletes files.

**Syntax:**
```bash
rm filename
```

**Example:**
```bash
rm notes.txt
```

**Working Principle:**

- Locates the specified file.
- Checks whether the operation is permitted.
- Removes its directory entry.
- The storage space can be reclaimed when no remaining references to the file exist.

**Important:** `rm` does not normally move files to the trash. Deleted files may be difficult or impossible to recover.

### 8.3 `-r` – Recursive Operation

**Purpose:** Allows commands such as `rm` to operate on directories and their contents recursively.

**Example:**
```bash
rm -r Linux
```

**Working Principle:**

- Enters the specified directory.
- Processes its contents, including subdirectories.
- Removes the contents and then the directory itself.

**Important:** `-r` means recursive. Be careful when using it because it can delete many files.

### 8.4 `cp` – Copy Files and Directories

**Purpose:** Copies files or directories to another location.

**Syntax:**
```bash
cp [options] source destination
```

**Example 1: Copy a file**
```bash
cp notes.txt backup.txt
```

Creates a copy named `backup.txt`.

**Example 2: Copy a file into a directory**
```bash
cp notes.txt Documents/
```

Copies the file into Documents.

**Example 3: Copy a directory**
```bash
cp -R Linux Linux_Backup
```

Copies the Linux directory and its contents into a new directory named Linux_Backup.

### 8.5 `-R` – Recursive Copy

**Purpose:** Copies directories and their contents recursively.

**Example:**
```bash
cp -R Linux Backup/
```

**Working Principle:**

- Identifies the source directory.
- Reads its contents.
- Copies files and subdirectories.
- Recreates the directory structure at the destination.

**Important:** `-R` and `-r` are commonly accepted as recursive options by GNU `cp`, although they are not interchangeable for every command.

---

## 9. Searching for Text and Files

### 9.1 `grep` – Search Text Inside Files

**Purpose:** Searches for specific words or patterns inside files.

**Syntax:**
```bash
grep [options] pattern filename
```

**Example:**
```bash
grep "Linux" notes.txt
```

**Output:**
```text
I am learning Linux.
Linux is an open-source operating system kernel.
```

**Working Principle:**

1. Receives the search pattern.
2. Reads the specified file.
3. Checks each line against the pattern.
4. Displays lines that match.

**Useful Options:**

Case-insensitive search:
```bash
grep -i "linux" notes.txt
```

Display line numbers:
```bash
grep -n "Linux" notes.txt
```

Search across multiple files:
```bash
grep "Linux" file1.txt file2.txt
```

### 9.2 `-r` – Recursive Search with grep

**Purpose:** Searches inside files located in a directory and its subdirectories.

**Example:**
```bash
grep -r "Linux" Documents/
```

**Working Principle:**

- Starts searching from the specified directory.
- Visits files inside that directory.
- Checks their contents for the requested pattern.
- Continues into subdirectories.
- Displays matching lines and filenames.

**Important:** With `grep`, `-r` means recursive searching. It is different from `rm -r`, which recursively deletes files and directories.

### 9.3 `find` – Search for Files and Directories

**Purpose:** Locates files and directories based on names, types, sizes, modification times, and other conditions.

**Syntax:**
```bash
find [starting_path] [conditions]
```

**Example 1: Find a file by name**
```bash
find /home/tingtong -name "notes.txt"
```

**Example Output:**
```text
/home/tingtong/Documents/notes.txt
```

**Working Principle:**

1. Starts searching from the specified directory.
2. Examines directory entries.
3. Checks each entry against the provided conditions.
4. Displays the paths of matching files or directories.

**More Examples:**

Find all text files:
```bash
find . -name "*.txt"
```

Find directories only:
```bash
find . -type d
```

Find files only:
```bash
find . -type f
```

Find files with a specific name, ignoring case:
```bash
find . -iname "notes.txt"
```

Find files modified within the last 7 days:
```bash
find . -mtime -7
```

---

## 10. Understanding Important Options

Options modify how a command works.

| Option | Meaning | Example |
|---|---|---|
| `-a` | Show hidden entries | `ls -a` |
| `-l` | Long listing format | `ls -l` |
| `-h` | Human-readable sizes | `ls -lh` |
| `-n` | Specify number of lines | `head -n 5 file.txt` |
| `-r` | Recursive operation/search | `rm -r folder` |
| `-R` | Recursive operation | `cp -R folder backup` |
| `-i` | Interactive confirmation | `rm -i file.txt` |
| `-p` | Create parent directories | `mkdir -p A/B` |
| `-f` | Force operation | `rm -f file.txt` |

**Remember:** The same option can have different meanings depending on the command.

---

## 11. Practical Exercise: Managing Files and Directories

Let's combine the commands learned in this lesson.

### Step 1: Navigate to Home

```bash
cd ~
pwd
```

### Step 2: Create a Linux Directory

```bash
mkdir Linux
cd Linux
```

### Step 3: Create Files

```bash
touch notes.txt commands.txt
ls -l
```

### Step 4: Add Content

```bash
echo "Linux Filesystem" > notes.txt
echo "Learning Linux commands" >> notes.txt
echo "File Management" >> commands.txt
```

`>` creates or overwrites a file, while `>>` appends content to an existing file.

### Step 5: Read File Contents

```bash
cat notes.txt
head -n 1 notes.txt
tail -n 1 notes.txt
less notes.txt
```

### Step 6: Search for Text

```bash
grep "Linux" notes.txt
```

### Step 7: Copy a File

```bash
cp notes.txt backup.txt
```

### Step 8: Rename a File

```bash
mv backup.txt linux_backup.txt
```

### Step 9: Create a Subdirectory

```bash
mkdir Documents
mv commands.txt Documents/
```

### Step 10: Find Files

```bash
find . -name "*.txt"
```

### Step 11: Remove a File

```bash
rm linux_backup.txt
```

### Step 12: Remove a Directory

```bash
rm -r Documents
```

---

## 12. Quick Command Reference

| Command | Purpose |
|---|---|
| `ls` | Lists files and directories |
| `cd` | Changes the current directory |
| `cat` | Displays file contents |
| `bat` | Displays files with syntax highlighting |
| `Tab` | Completes commands and paths |
| `head` | Displays the beginning of a file |
| `tail` | Displays the end of a file |
| `-n` | Specifies the number of lines |
| `more` | Reads files page by page |
| `less` | Reads files with flexible navigation |
| `touch` | Creates an empty file or updates timestamps |
| `mkdir` | Creates directories |
| `mv` | Moves or renames files |
| `rm` | Removes files |
| `-r` | Enables recursive operations |
| `cp` | Copies files |
| `-R` | Enables recursive copying |
| `grep` | Searches text inside files |
| `find` | Searches for files and directories |

---

## 13. Key Concepts Learned

1. **Filesystem structure:** Understanding how Linux organizes files and directories.
2. **Root directory:** Understanding `/` as the starting point of the filesystem.
3. **Home directory:** Understanding `/home` and personal user directories.
4. **File paths:** Understanding absolute and relative paths.
5. **Navigation:** Moving between directories using `ls` and `cd`.
6. **Reading files:** Using `cat`, `bat`, `head`, `tail`, `more`, and `less`.
7. **Tab completion:** Automatically completing commands and paths.
8. **File creation:** Creating files and directories using `touch` and `mkdir`.
9. **File management:** Moving, renaming, copying, and deleting files.
10. **Searching:** Finding filenames with `find` and searching file contents with `grep`.

**Conclusion:** The Linux filesystem provides a structured way to organize and manage data. Understanding directory structures, file paths, navigation, file operations, and searching commands is essential for working efficiently with Linux and preparing for more advanced system administration and scripting.