# Setup Check (Week 1 project)

My first project in the zero-to-devsecops roadmap. It proves my learning setup works.

## My setup checklist

- [x] OS: CachyOS (Arch-based Linux)
- [x] Shell: zsh
- [x] Python 3 installed and working
- [x] Code editor installed
- [x] Git installed and configured
- [x] GitHub account and repo connected over SSH
- [x] First scripts saved and pushed

## Files

- `sysinfo.py`: prints OS, kernel, architecture, hostname and Python version
- `check_tools.py`: checks that the tools I need are installed (stretch task)

## How to run

```bash
python sysinfo.py
python check_tools.py
```

## Sample output

`python sysinfo.py`

```bash
❯ python week-01/project-setup-check/sysinfo.py                                             ─╯
=== System Info === 
Operating system : Linux
Kernel version   : 7.4.0-3-cachyos
Architecture     : x86_64
Hostname         : tings-lap
Python version   : 3.14.10
Python location  : /usr/bin/python
```

`python check_tools.py`

```bash
❯ python week-01/project-setup-check/check_tools.py                              ─╯
[ok] ____ python found at /usr/bin/python
[ok] ____ git found at /usr/bin/git
[ok] ____ ssh found at /usr/bin/ssh
[ok] ____ zsh found at /usr/bin/zsh
[ok] ____ code found at /usr/bin/code
[ok] ____ yay found at /usr/bin/yay
```

## What I learned

- Python functions can return several values
- The shell finds commands through the PATH variable
