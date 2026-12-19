# Pre-start Day 1 (19 Dec 2026): Linux and your system

Detailed answers to Q1-Q8 and Q17-Q24. For each question there is a short answer, the details, commands to try on your own CachyOS, and a self-check.

**How to use this file:** read one answer, close the file, then explain it in your own words (aloud or in writing). Run the "Try it" commands in your terminal. They are all safe (they only read information), unless a note says otherwise.

---

## Q1. Operating system and kernel

**Short answer:** An operating system (OS) is the software that manages the hardware and lets programs run. The kernel is its core: the part that talks directly to the hardware.

**Details**
- Without an OS, every program would need to know how to control your CPU, memory, disk, keyboard, screen, and network card. The OS does that once, so programs do not have to.
- The kernel's main jobs:
  - **Process scheduling:** deciding which program uses the CPU and for how long.
  - **Memory management:** giving each process its own memory and keeping them apart.
  - **Device drivers:** talking to hardware (disk, GPU, Wi-Fi card).
  - **Filesystems:** reading and writing files on storage.
  - **Networking:** the TCP/IP stack that sends and receives packets.
  - **Security:** enforcing users, permissions, and isolation.
- Programs ask the kernel for services through **system calls** (for example "open this file" or "send this data"). The kernel runs in a protected mode (kernel space). Your programs run in user space, so one buggy program cannot easily crash the whole machine.
- An OS is more than the kernel. It also includes system libraries, command-line tools, a shell, and usually a desktop.

**Try it**
```zsh
uname -r          # your kernel version
uname -a          # kernel name, version, architecture
cat /proc/version # kernel build information
```

**Check yourself:** Why can a crashing app (like a browser) not normally bring down the whole system?

---

## Q2. What is Linux

**Short answer:** Linux is a kernel, started by Linus Torvalds in 1991. In everyday speech, "Linux" means a whole operating system built around that kernel. It is open source.

**Details**
- **History:** Linus Torvalds, then a student in Finland, began Linux as a hobby project in 1991. He wanted a free kernel similar to Unix. It grew through contributions from thousands of developers and companies.
- **Kernel vs system:** The Linux kernel alone is not usable. Most Linux systems combine it with tools from the **GNU project** (the shell, core utilities such as `ls` and `cp`, the compiler). That is why some people say "GNU/Linux".
- **Open source:** the source code is public. You can read it, change it, and share it, under a license (the kernel uses GPLv2).
- **Unix heritage:** Linux follows the design ideas of Unix: small tools that do one job, text as a common format, and everything accessible as a file. Skills you learn on Linux transfer to macOS and to servers.
- **Where Linux runs:** most web servers, almost all cloud machines, Android phones (which use the Linux kernel), routers, smart TVs, supercomputers, and many embedded devices. This is why DevOps and security jobs expect Linux skills.

**Try it**
```zsh
uname -s          # prints: Linux
uname -r          # the kernel version
```

**Check yourself:** Is Linux an OS or a kernel? Why is the answer "both, depending on who is talking"?

---

## Q3. Distribution, CachyOS, rolling release

**Short answer:** A distribution (distro) is a complete OS built around the Linux kernel. CachyOS is an Arch-based distro. "Rolling release" means you keep updating and never do a big version upgrade.

**Details**
- A distro bundles: the kernel, an init system (usually systemd), a package manager, command-line tools, a desktop environment, default settings, and an installer. Different teams choose different parts, so distros feel different.
- **Distro families:**
  - **Debian family:** Debian, Ubuntu, Linux Mint. Package manager: `apt`, packages `.deb`.
  - **Red Hat family:** Fedora, RHEL, Rocky, AlmaLinux. Package manager: `dnf`, packages `.rpm`.
  - **Arch family:** Arch, Manjaro, EndeavourOS, CachyOS. Package manager: `pacman`.
- **CachyOS** is based on Arch Linux. It focuses on performance, offering optimized packages and kernels, and it uses its own repositories alongside Arch's. It is easier to install than plain Arch.
- **Rolling release vs fixed release:**
  - Rolling (Arch, CachyOS): packages update continuously. You always get recent software, but updates can occasionally break something, so you need to read update news and take care.
  - Fixed (Ubuntu LTS, Debian stable): a new version every so often, supported for years. Software is older but changes are more predictable.
- **Why this matters for your career:** many servers and cloud images run Ubuntu, Debian, or RHEL-family systems. That is why your plan adds an Ubuntu Server VM in Week 6. The concepts stay the same, but commands like the package manager change.

**Try it**
```zsh
cat /etc/os-release   # your distro information (ID_LIKE=arch)
uname -r              # your kernel; it may include "cachyos"
```

**Check yourself:** If you had to run a production web server for a client, would you choose a rolling or a fixed release? Why?

---

## Q4. Terminal vs shell vs command line

**Short answer:** The terminal is the window. The shell is the program inside it that runs your commands. The command line is the text-based way of giving instructions.

**Details**
- **Terminal (terminal emulator):** the application that displays text and sends your keystrokes to a program. Examples: Konsole, Alacritty, kitty, GNOME Terminal. It does not run commands itself.
- **Shell:** a program that reads what you type, interprets it, and runs commands. Examples: bash, zsh, fish, sh. When you type `ls`, the shell finds the `ls` program and runs it.
- **Command line (CLI):** the interface style: type commands as text instead of clicking in a GUI (graphical user interface).
- **How they fit:**
  ```
  You type -> terminal -> shell -> runs program (ls, python, git) -> output -> terminal shows it
  ```
- A shell is also a **scripting language**: you can put commands in a file (a script) and run it. This is how automation works.
- `$SHELL` shows your **login shell** (the default shell for your account). The shell you are running at this moment can differ if you started another one inside the terminal.
- **TTY:** the old name for a terminal. On Linux you can switch to text-only consoles (often with Ctrl+Alt+F3), which is useful when the desktop breaks.

**Try it**
```zsh
echo $SHELL            # your login shell, probably /usr/bin/zsh
ps -p $$ -o comm=      # the shell you are running right now
echo $TERM             # terminal type
```

**Check yourself:** If you closed the terminal window while a command was running in it, what would happen and why?

---

## Q5. zsh and the ~/.zshrc file

**Short answer:** zsh is a shell, like bash, with more features for interactive use. `~/.zshrc` is the file zsh reads each time you open an interactive shell.

**Details**
- **What zsh adds over bash:** stronger tab completion (it completes options, paths, even git branches), spelling correction, shared command history across sessions, powerful globbing (wildcards), themes, and plugins (autosuggestions, syntax highlighting).
- **Your prompt:** the colorful prompt with symbols like `❯` usually comes from a theme or prompt tool configured in `~/.zshrc` or a file it loads. That is cosmetic. You can change it later.
- **What goes in `~/.zshrc`:**
  - **aliases:** shortcuts, for example `alias ll='ls -lah'`
  - **PATH changes:** where the shell looks for programs
  - **environment variables:** like `EDITOR`
  - **prompt, theme, and plugin settings**
  - **functions**
- **Other startup files:** `~/.zshenv` (read by every zsh), `~/.zprofile` (login shells), `~/.zlogin`. Beginners mostly use `~/.zshrc`.
- **Differences from bash that can surprise you:**
  - Arrays start at **1**, not 0.
  - An unmatched wildcard (for example `ls *.xyz`) stops with "no matches found" instead of passing the pattern through.
  - Unquoted variables are not split into words the way bash does.
- **Scripts still use bash:** start your scripts with `#!/usr/bin/env bash` so they behave the same everywhere (servers often have bash, not zsh).
- **Safe editing habit:** back up before changing it, and reload with `source`:
  ```zsh
  cp ~/.zshrc ~/.zshrc.bak
  source ~/.zshrc
  ```

**Try it**
```zsh
zsh --version
alias                    # aliases already defined
echo $PATH               # directories searched for programs
alias hi='echo hello'    # temporary alias (gone when you close the terminal)
hi
```

**Check yourself:** Why would you start a script with `#!/usr/bin/env bash` even though your own shell is zsh?

---

## Q6. Package manager and pacman

**Short answer:** A package manager installs, updates, and removes software and its dependencies from trusted repositories. On Arch-based systems it is `pacman`.

**Details**
- A **package** is an archive containing a program's files plus information about what it depends on. The package manager downloads packages from **repositories**, checks their signatures, installs them, and tracks everything it installed so removal is clean.
- **Why not download installers from websites:** repositories are signed and maintained, dependencies are solved automatically, and one command updates everything.
- **Essential pacman commands:**

  | Command | What it does |
  |---|---|
  | `sudo pacman -Syu` | Update the package database and upgrade the whole system |
  | `sudo pacman -S name` | Install a package |
  | `pacman -Ss word` | Search repositories |
  | `pacman -Si name` | Info about a repository package |
  | `pacman -Q` | List installed packages |
  | `pacman -Qi name` | Info about an installed package |
  | `pacman -Ql name` | List files a package installed |
  | `pacman -Qo /path/file` | Which package owns a file |
  | `sudo pacman -Rs name` | Remove a package and unneeded dependencies |

- **Why partial upgrades are dangerous on Arch:** Arch supports only full system upgrades. If you refresh the database and install one new package without upgrading everything (for example `pacman -Sy name`), that package may need newer libraries than your installed ones, and programs can break. Always use `-Syu`, never `-Sy` alone.
- **Rolling-release habits:** read the Arch news page before large updates, keep your system updated regularly, and consider filesystem snapshots (for example with btrfs) so you can roll back.
- **Related places:** configuration in `/etc/pacman.conf`, mirror list in `/etc/pacman.d/mirrorlist`, downloaded packages in `/var/cache/pacman/pkg/`.
- **AUR (Arch User Repository):** user-submitted build scripts for software not in the official repos, used with helpers like `paru` or `yay`. It is not reviewed like the main repos, so read the build file (PKGBUILD) before installing.
- **Other distros:** Ubuntu/Debian use `apt`, Fedora/RHEL use `dnf`. Same idea, different commands (you will compare apt and pacman in Week 6).

**Try it**
```zsh
pacman -Q | wc -l          # how many packages you have installed
pacman -Qi bash            # details of one installed package
pacman -Ql bash | head     # first files that package installed
pacman -Qo /usr/bin/ls     # which package provides ls
```

**Check yourself:** What exact problem can happen if you run `pacman -Sy somepackage` and then install that package?

---

## Q7. Root, normal user, sudo

**Short answer:** root is the all-powerful administrator account. A normal user is limited. `sudo` lets an allowed user run one command with root's power.

**Details**
- **root:** the user with ID **0**. The kernel does not apply normal permission checks to it. It can read, change, or delete any file, install software, kill any process, and change system settings.
- **Normal user:** can change only their own files (in `/home/username`) and anything else they have been given permission for. A mistake or malware running as a normal user can only damage that user's files.
- **Principle of least privilege:** use the lowest privilege that gets the job done. Work as a normal user every day, and use root only for admin tasks.
- **sudo:** "superuser do". It runs one command as root after checking you are allowed (listed in the sudoers configuration, often through the `wheel` group on Arch). It asks for **your** password, not root's, and logs what you did.
- **Why be careful:**
  - A typo with sudo can wreck the system. For example, an extra space in a delete command (`rm -rf /some/folder /`) can target the wrong thing.
  - Pasting commands from the internet into a terminal with sudo gives them full control. Always understand a command before running it, especially anything like `curl ... | sudo bash`.
  - Malware or a compromised account with root access can take over the whole machine. This is why attackers aim for "privilege escalation".
- **Don't log in as root for daily work, and avoid `sudo su` habits.** Use `sudo` for single commands.
- Edit the sudoers file only with `visudo`, which checks syntax so you do not lock yourself out.

**Try it**
```zsh
whoami            # your username
id                # user ID, group ID, and groups
ls -ld /root      # root's home: you probably cannot enter it
ls /root          # expect: Permission denied (that is normal)
sudo -l           # what you are allowed to run with sudo (asks your password)
```

**Check yourself:** Why is it safer to run daily work as a normal user than as root, even if you are careful?

---

## Q8. Everything is a file; /, /home, /etc

**Short answer:** In Linux, almost everything (documents, devices, running processes, even some network connections) is presented as a file or directory, so the same tools work on all of them. The filesystem is one tree that starts at `/`.

**Details**
- **"Everything is a file" in practice:**
  - Regular files: documents, programs, images.
  - Directories: folders (also special files that list other files).
  - **Device files** in `/dev`: your disk appears as something like `/dev/nvme0n1` or `/dev/sda`. `/dev/null` discards anything written to it.
  - **Virtual files** in `/proc` and `/sys`: the kernel shows live information as files, for example `/proc/cpuinfo` and `/proc/meminfo`.
  - Sockets and pipes: connections between programs.
- **Why it matters:** because tools like `cat`, `grep`, `less`, and `>` work on all of these, you can inspect the whole system with a small set of commands.
- **One tree, no drive letters:** unlike Windows `C:` and `D:`, everything hangs under `/`. Other disks and USB sticks are **mounted** at a folder.
- **Important directories:**

  | Path | Purpose |
  |---|---|
  | `/` | The root of the whole tree |
  | `/home` | Users' personal files (yours is `/home/yourname`, shortcut `~`) |
  | `/root` | The root user's home |
  | `/etc` | System configuration files (mostly text) |
  | `/usr` | Installed programs and libraries |
  | `/bin`, `/sbin`, `/lib` | On Arch these are links to folders in `/usr` |
  | `/var` | Changing data: logs (`/var/log`), caches, package database |
  | `/tmp` | Temporary files, cleared on reboot |
  | `/dev` | Device files |
  | `/proc`, `/sys` | Live kernel and process information |
  | `/boot` | Boot loader and kernel files |
  | `/mnt`, `/media` | Places to mount extra disks |
  | `/opt` | Optional third-party software |

- **Case sensitive:** `Notes.md` and `notes.md` are different files.
- **Hidden files** start with a dot (`.zshrc`). Show them with `ls -a`.

**Try it**
```zsh
ls /                          # the top of the tree
ls /dev | head                # device files
head -n 5 /proc/cpuinfo       # CPU information, as a file
head -n 3 /proc/meminfo       # memory information, as a file
ls -l /bin                    # a link into /usr/bin on Arch
```

**Check yourself:** Where would you look to find a program's configuration, and where would you look for its log files?

---

## Q17. Absolute vs relative paths

**Short answer:** A file holds data. A directory holds a list of files and other directories. An absolute path starts at `/`. A relative path starts from where you are now.

**Details**
- **File vs directory:** a file stores content (text, an image, a program). A directory is a container that organizes files into a tree. Directories can contain other directories.
- **Absolute path:** starts with `/` and always means the same location, no matter where you are. Example: `/home/mahfuz0127/zero-to-devsecops/README.md`.
- **Relative path:** does not start with `/` and is interpreted from your **current working directory**. If you are in `/home/mahfuz0127`, then `zero-to-devsecops/README.md` points to the same file.
- **Special names:**
  - `.` is the current directory.
  - `..` is the parent directory (one level up).
  - `~` is your home directory.
  - `-` (with `cd -`) is the previous directory you were in.
- **Useful habits:**
  - `pwd` tells you where you are.
  - Press Tab to complete names so you avoid typos.
  - File names with spaces need quotes (`"my file.txt"`) or backslashes.
- **Why it matters:** scripts and cron jobs often run from a different directory than you expect. Using absolute paths in scripts avoids "file not found" bugs.

**Try it**
```zsh
pwd
cd /etc && pwd
cd ~ && pwd
cd .. && pwd
cd -                  # go back to the previous directory
ls -a                 # include hidden files
realpath .            # the absolute path of the current directory
```

**Check yourself:** If you are in `/home/you/projects`, what does `../notes.md` refer to as an absolute path?

---

## Q18. ls -l columns and rwx permissions

**Short answer:** `ls -l` prints one line per file: type and permissions, link count, owner, group, size, modified time, and name. `r`, `w`, `x` mean read, write, execute.

**Details**
- Example line:
  ```
  -rwxr-xr-- 1 mahfuz users 4096 Dec 19 10:00 script.sh
  ```
- **Columns, left to right:**
  1. **Type and permissions:** `-rwxr-xr--` (explained below)
  2. **Link count:** number of hard links (for a directory, roughly the number of subdirectories plus 2)
  3. **Owner:** the user who owns the file
  4. **Group:** the group that owns the file
  5. **Size** in bytes (use `ls -lh` for human-readable sizes)
  6. **Modified date and time**
  7. **Name**
- **The permission string** has 10 characters:
  - Character 1: type. `-` is a regular file, `d` a directory, `l` a symbolic link.
  - Characters 2-4: permissions for the **owner** (user).
  - Characters 5-7: permissions for the **group**.
  - Characters 8-10: permissions for **others** (everyone else).
- **What r, w, x mean:**

  | | On a file | On a directory |
  |---|---|---|
  | `r` (read) | view the contents | list the names inside |
  | `w` (write) | change the contents | create, delete, rename files inside |
  | `x` (execute) | run it as a program | enter it (`cd`) and access items inside |
  | `-` | permission not given | permission not given |

- **Reading the example:** owner can read, write, execute (`rwx`); group can read and execute (`r-x`); others can only read (`r--`).
- **Numbers (you will use these in Week 4):** r=4, w=2, x=1, added together per group. `rwx`=7, `r-x`=5, `r--`=4, so the example is **754**. A common file mode is 644 (`rw-r--r--`); a common program mode is 755.
- **Why it matters for security:** wrong permissions are a classic vulnerability. A file that others can write to, or a private key that others can read, is a real risk. SSH even refuses to use a private key whose permissions are too open.

**Try it**
```zsh
ls -l ~                # your home directory in long format
ls -la ~               # include hidden files
ls -ld /etc            # info about the directory itself
ls -l /etc/passwd      # a file readable by everyone
stat ~/.zshrc          # detailed info, including permissions in numbers
```

**Check yourself:** What permissions does `-rw-r--r--` give to the owner, the group, and others? What number is it?

---

## Q19. Process, program, PID

**Short answer:** A program is a file on disk. A process is a running copy of it. The PID is the process's unique ID number.

**Details**
- **Program:** instructions stored on disk (for example `/usr/bin/python`). It does nothing until it is started.
- **Process:** a program in execution, with its own memory, open files, environment variables, user, and state. Starting the same program twice gives two processes.
- **PID (process ID):** a number the kernel assigns to each process. Use it to inspect or stop a process.
- **PPID:** the parent's PID. Processes form a tree: a new process is created by an existing one (the shell starts `ls`, for example). The very first process (PID 1) is **systemd**, which starts the rest.
- **States:** running, sleeping (waiting for something, most common), stopped, and zombie (finished but not yet cleaned up by its parent).
- **Threads:** one process can have several threads running parts of its work at once.
- **Foreground and background:** a foreground command holds your terminal. Add `&` to run in the background, press Ctrl+Z to pause, and use `jobs`, `bg`, and `fg` to manage them.
- **Stopping processes:** `kill PID` asks politely (SIGTERM). `kill -9 PID` forces it as a last resort. Be careful what you kill.
- **Why it matters:** DevOps and security work involves watching what is running, finding processes using too much CPU or memory, and spotting suspicious ones.

**Try it**
```zsh
echo $$                  # PID of your current shell
ps                       # processes in this terminal
ps aux | head            # all processes (first lines)
pgrep -a zsh             # find processes by name
ps -ef | head -n 5       # includes the PPID column
top                      # live view; press q to quit
```

**Check yourself:** Can two processes come from the same program? Give one example you have seen.

---

## Q20. Services and systemd

**Short answer:** A service (daemon) is a program that runs in the background to provide something, like SSH access or a web server. systemd is the system that starts, stops, and supervises services.

**Details**
- **Service/daemon:** a long-running background process with no user interface. Examples: `sshd` (remote login), `nginx` (web server), `NetworkManager` (network connections), `cron` (scheduled jobs).
- **systemd:**
  - It is the **init system**: the first process (PID 1) at boot.
  - It starts services in the right order, restarts them if they crash, and can start them at boot.
  - It also handles logging (journald), timers (like cron), and more.
- **Unit files:** each service is described by a text file such as `/usr/lib/systemd/system/sshd.service`. Your own changes go in `/etc/systemd/system/`.
- **Main commands:**

  | Command | What it does |
  |---|---|
  | `systemctl status name` | Is it running? Last log lines |
  | `sudo systemctl start name` | Start it now |
  | `sudo systemctl stop name` | Stop it now |
  | `sudo systemctl restart name` | Stop then start |
  | `sudo systemctl enable name` | Start automatically at boot |
  | `sudo systemctl disable name` | Do not start at boot |
  | `sudo systemctl enable --now name` | Enable and start in one step |
  | `systemctl --failed` | Show failed services |
  | `journalctl -u name` | Logs for one service |

- **start vs enable:** `start` affects now. `enable` affects the next boot. They are independent, a very common beginner confusion.
- **Security link:** every running service is a possible attack surface. Hardening often means disabling services you do not need. You will practice this in Weeks 12 and 17.

**Try it**
```zsh
systemctl status NetworkManager                 # a common service (name may differ on your setup)
systemctl list-units --type=service --state=running | head
systemctl --failed                              # should ideally be empty
journalctl -b -p err | tail                     # recent error-level log lines since boot
```

**Check yourself:** You installed nginx, ran `systemctl start nginx`, and rebooted. Why might nginx not be running afterwards?

---

## Q21. Open source licenses

**Short answer:** A license is the legal permission that says what you may do with software. Linux is free to use because its license allows it, and open source licenses let you read, change, and share the code under certain rules.

**Details**
- **Open source:** the source code is available and the license lets you use, study, modify, and distribute it.
- **"Free" has two meanings:** free as in *price* (no cost) and free as in *freedom* (you can control the software). Open source software is usually both, though companies can still sell support and services.
- **Common licenses:**
  - **GPL (GNU General Public License):** *copyleft*. You can use and change the code, but if you distribute a modified version, you must also release it under the GPL with source code. The Linux kernel uses GPLv2.
  - **MIT:** very permissive. You can do almost anything, even use it in closed commercial software, if you keep the copyright and license notice.
  - **Apache 2.0:** permissive like MIT, plus an explicit patent grant.
  - **BSD:** permissive, similar to MIT.
  - **Proprietary:** the source is closed and use is restricted by the vendor's terms.
- **How companies earn money from Linux:** support, training, certified enterprise versions (Red Hat), cloud hosting, and custom development. Nobody sells the kernel itself.
- **Why it matters for you:**
  - When you freelance, check the license of any library before using it in client work.
  - Contributing to open source (even documentation fixes) is a strong portfolio item.
  - Putting a license file in your own repos tells others how they may use your code. Without one, the default is "all rights reserved".

**Try it**
```zsh
pacman -Qi bash | grep -i licenses
pacman -Qi zsh | grep -i licenses
pacman -Qi python | grep -i licenses
```

**Check yourself:** What is the main difference between the GPL and the MIT license?

---

## Q22. stdin, stdout, stderr, redirection, pipes

**Short answer:** Every process has three standard streams: input, normal output, and error output. Redirection sends these to files, and pipes connect one command's output to another's input.

**Details**
- **The three streams:**

  | Name | Number | Default | Purpose |
  |---|---|---|---|
  | stdin | 0 | keyboard | input to the program |
  | stdout | 1 | screen | normal output |
  | stderr | 2 | screen | error messages |

- **Redirection operators:**

  | Operator | Meaning |
  |---|---|
  | `>` | write stdout to a file (**overwrites** it) |
  | `>>` | append stdout to a file |
  | `<` | read stdin from a file |
  | `2>` | write stderr to a file |
  | `2>&1` | send stderr to the same place as stdout |
  | `&>` | both stdout and stderr to a file (works in zsh and bash) |
  | `/dev/null` | a "black hole" file that discards output (`cmd 2> /dev/null`) |

- **Pipe `|`:** connects the stdout of the left command to the stdin of the right one. You can chain many.
  ```zsh
  ls /etc | wc -l              # how many entries are in /etc
  ps aux | grep sshd           # find sshd among processes
  cat access.log | sort | uniq -c | sort -nr | head   # common log analysis chain
  ```
- **tee** shows output on screen and saves it to a file at the same time: `cmd | tee out.txt`.
- **Unix philosophy:** small tools that each do one job, combined through pipes. You will use this constantly for log analysis in security and DevOps.
- **Warning:** `>` silently overwrites an existing file. A typo can destroy a file. You can make zsh safer with `setopt noclobber`.
- **Why separate stderr from stdout:** you can save results to a file and still see errors on screen, or keep them in separate logs.

**Try it** (run in `/tmp` so you do not clutter your repo)
```zsh
cd /tmp
ls /nonexistent                       # error shown on screen (stderr)
ls /nonexistent 2> err.txt            # error saved; nothing on screen
cat err.txt
ls / > root-list.txt                  # stdout to a file
ls /etc | wc -l                       # pipe
ls /etc | head -n 5 | tee first5.txt  # pipe plus save
ls /etc /nonexistent > out.txt 2> err2.txt
rm -f err.txt root-list.txt first5.txt out.txt err2.txt   # clean up
```

**Check yourself:** What is the difference between `cmd > file` and `cmd >> file`? What does `cmd 2> /dev/null` do?

---

## Q23. RAM vs disk storage

**Short answer:** RAM is fast, temporary working memory. Disk storage is slower, permanent storage. RAM is lost at power off; the disk keeps its data.

**Details**
- **RAM (memory):**
  - Holds the programs and data currently in use.
  - Very fast, small (for example 8-32 GB on a laptop), and **volatile**: everything is lost when power goes off.
  - If you run out, the system slows down or kills processes.
- **Disk storage (SSD, NVMe, HDD):**
  - Holds the OS, programs, and your files permanently.
  - Slower, much larger (hundreds of GB to TB), and **non-volatile**: data stays after power off.
- **How they work together:** when you start a program, it is **loaded from disk into RAM**. Edits to an open file live in RAM until you save them to disk. This is why unsaved work is lost in a crash.
- **Page cache:** Linux uses free RAM to cache recently used files so they open faster. A command like `free` may show little "free" memory, which is normal. The **available** column is the useful number.
- **Swap:** part of the disk (or compressed memory, "zram", on many systems) used as overflow when RAM is full. It is much slower than RAM.
- **OOM killer:** if memory runs out completely, the kernel may kill a process to save the system (Out Of Memory killer).
- **The memory hierarchy (fast and small to slow and large):** CPU registers, CPU cache, RAM, SSD, HDD. Each level is slower but bigger.
- **Why it matters:** diagnosing "the server is slow" often means checking memory use and disk space. A full disk (`/var` with giant logs) is a very common outage cause.

**Try it**
```zsh
free -h                  # RAM and swap, human readable
df -h /                  # disk space used on the root filesystem
lsblk                    # disks and partitions
swapon --show            # active swap devices
head -n 3 /proc/meminfo  # raw memory information
```

**Check yourself:** You edited a document but did not save, and the power went out. Which part of the computer lost your work, and why?

---

## Q24. Filesystem and partition

**Short answer:** A partition is a section of a disk. A filesystem is the format and structure used to store files on that partition.

**Details**
- **Disk:** the physical (or virtual) storage device, for example `/dev/nvme0n1` or `/dev/sda`.
- **Partition:** a slice of a disk, for example `/dev/nvme0n1p1` or `/dev/sda1`. One disk can have several. The list of partitions is stored in a **partition table** (modern systems use **GPT**; older ones use **MBR**).
- **Filesystem:** the on-disk format that organizes files, names, permissions, and where the data sits. A new partition must be **formatted** with a filesystem before it can be used.
- **Common Linux filesystems:**
  - **ext4:** the long-time default. Stable, simple, fast.
  - **btrfs:** modern. Supports snapshots (instant copies of a state), compression, and checksums. Handy for rolling-release systems because you can roll back after a bad update.
  - **xfs:** good for large files and servers (common on RHEL-family systems).
  - **FAT32 / exFAT:** used for USB sticks and the EFI boot partition.
  - **NTFS:** Windows' filesystem.
- **Mounting:** to use a filesystem, the kernel **mounts** it at a directory (a mount point). For example, your root filesystem is mounted at `/`. The file `/etc/fstab` lists what is mounted at boot.
- **EFI System Partition (ESP):** a small FAT32 partition that holds the boot loader on UEFI systems. Usually mounted at `/boot` or `/boot/efi`.
- **Which one do you have?** It depends on what you chose when you installed CachyOS (the installer offers several, and btrfs and ext4 are common). Check the real answer on your machine; do not assume.
- **Danger zone:** commands like `fdisk`, `mkfs`, and `dd` can erase data. Use only read commands like the ones below until you understand them.

**Try it**
```zsh
lsblk -f                 # disks, partitions, filesystem types, mount points
df -hT                   # used space and the filesystem type of each mount
findmnt /                # what is mounted at the root
cat /etc/fstab           # what is mounted at boot (read only)
```

**Check yourself:** What is the difference between a partition and a filesystem? Why might a btrfs snapshot be useful before a big system update?

---

## Quick summary

| # | Topic | One-line takeaway |
|---|---|---|
| 1 | OS and kernel | The kernel manages hardware; the OS is the whole system around it |
| 2 | Linux | A kernel from 1991 (Linus Torvalds), open source, runs most servers |
| 3 | Distro | CachyOS is Arch-based and rolling; others are Debian or Red Hat family |
| 4 | Terminal/shell | Terminal shows, shell runs your commands |
| 5 | zsh | A friendly bash-like shell; config in ~/.zshrc |
| 6 | pacman | Always `-Syu`, never partial upgrades |
| 7 | root/sudo | Use least privilege; sudo only when needed |
| 8 | Everything is a file | One tree from `/`; learn the main directories |
| 17 | Paths | Absolute starts with `/`; relative starts from here |
| 18 | ls -l | Owner/group/others and r/w/x (4/2/1) |
| 19 | Processes | Program on disk vs running process with a PID |
| 20 | systemd | Starts and supervises services; start vs enable |
| 21 | Licenses | GPL is copyleft; MIT is permissive |
| 22 | Streams | `>`, `>>`, `2>`, and pipes connect commands |
| 23 | RAM vs disk | Fast and volatile vs slow and permanent |
| 24 | Filesystem | Partition is a slice; filesystem is the format |


