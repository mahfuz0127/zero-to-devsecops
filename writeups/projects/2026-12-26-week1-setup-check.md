---
title: "Week 1: Setup Check"
date: 2026-12-26
status: completed
tags: [linux, python, boot-dev, setup, cli]
---

# Week 1: Setup Check

Completed Week 1 foundations across Linux and Python, then verified the local environment with two CLI scripts[cite: p13n-ltm].

## Completed Chapters

### Linux (boot.dev)

- **Command Line**: Navigated directories, ran flags/arguments, piped output, and chained commands in Zsh.
- **Filesystem**: Worked with paths, permissions, mounts, and standard directories (`/`, `/home`, `/etc`, `/var`, `/mnt`).
- **Programs**: Checked running processes, environment variables (`PATH`), exit codes, and package managers.

### Python (boot.dev)

- **Introduction**: Ran scripts from the terminal and read tracebacks cleanly.
- **Variables**: Used core types (`str`, `int`, `float`, `bool`) and f-strings.
- **Functions**: Wrote small reusable functions with clear inputs and return values.
- **Scope**: Practiced local vs. global variable access and avoided accidental shadowing.

## Weekly Project Scripts

### `sysinfo.py`

Prints basic OS, kernel, architecture, Python runtime, and disk usage details using standard library modules (`platform`, `sys`, `shutil`).

`check_tools.py`

Checks whether required CLI tools are available in PATH and reports missing ones with a non-zero exit code.
