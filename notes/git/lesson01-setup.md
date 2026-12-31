# Lesson 1: What Git is and how to set it up

Git is a **version control system**: it records snapshots of your project so you can see what changed, go back, and work with others. Git runs on your computer. GitHub and GitLab are websites that host copies of Git repositories.

## Install

- Windows: download from git-scm.com and use **Git Bash** for this course.
- macOS: run `xcode-select --install` or `brew install git`.
- Ubuntu/Debian: run `sudo apt install git`.

## Configure it once

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --global core.editor "nano"
git config --list
```

## Practice

Run `git help config` and `git config -h`. Notice the difference between the full manual and the short help.

## Challenge

Find out which config file your user name is stored in, using one Git command.

## Answer (try first)

`git config --show-origin user.name`
