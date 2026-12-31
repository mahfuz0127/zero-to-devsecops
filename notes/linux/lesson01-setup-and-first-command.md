## Lesson 1: Setup and First Commands

### What is Linux?

Linux is the **kernel**, the core of an operating system that controls the hardware. A **distribution** (distro) is the kernel plus tools and apps, such as Ubuntu, Debian or Fedora. We'll use **Arch-(cauchyOS)**.

### Setup (choose one)

- **Windows 10 or 11:** Open PowerShell as Administrator, run `wsl --install`, then restart. This is the easiest option.
- **Any computer:** Install VirtualBox and create an Ubuntu virtual machine.
- **Already on Linux or Mac:** Open the Terminal. Most of this lesson works on a Mac, but later lessons differ.

### Understanding the prompt

```
rahim@laptop:~$
```

`rahim` is the user, `laptop` is the computer, `~` means your home folder, and `$` means a normal user (`#` means root, the administrator).

### Command structure

```
command   options   argument
ls        -l        /etc
```

Linux is **case-sensitive**, so `ls` works but `LS` doesn't.

### Your first commands

| Command   | What it does                                  |
| --------- | --------------------------------------------- |
| `whoami`  | Shows your username                           |
| `pwd`     | Shows which folder you're in                  |
| `ls`      | Lists files                                   |
| `cd`      | Changes folder                                |
| `date`    | Shows date and time                           |
| `clear`   | Clears the screen                             |
| `history` | Shows previous commands                       |
| `man ls`  | Opens the manual for `ls` (press `q` to quit) |

### Moving around

Linux has one folder tree starting at `/` (the **root directory**).

```bash
pwd          # /home/rahim
cd /etc      # go to the system settings folder
ls           # see what's inside
cd ..        # go up one level, to /
cd ~         # go back home
cd -         # return to the previous folder
```

A path starting with `/` is **absolute** (`/var/log`). Otherwise it's **relative** to where you are (`log`).

### Useful shortcuts

- `Tab` completes names.
- `↑` brings back the last command.
- `Ctrl + C` stops a running command.

---

## Practice

Type these yourself and notice what changes:

```bash
whoami
pwd
ls
ls -a        # includes hidden files (names starting with .)
ls -lh /etc  # detailed list with readable sizes
cd /var/log
pwd
cd
pwd
```

## Challenges

1. **Easy:** Which command shows your current folder, and what output did you get?
2. **Easy:** How many hidden items can you find in your home folder? Don't count `.` and `..`.
3. **Medium:** Go to `/usr/bin`, then return home using the shortest possible command.
4. **Medium:** Use `man ls` to find the option that sorts files by size.
5. **Hero:** You're in `/var/log`. Using a **relative path only**, move to `/etc` in one command.
