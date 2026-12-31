# **Git Setup Commands**

Git setup means configuring Git on computer so you can track changes, identify yourself as a contributor, connect to GitHub, and manage repositories.

Since you're using CachyOS (Arch Linux), I'll use Linux terminal commands.

## **1. Install and check Git**

| Command              | Use                              |
| -------------------- | -------------------------------- |
| `sudo pacman -S git` | Install Git                      |
| `git --version`      | Check installed Git version      |
| `which git`          | Find Git executable location     |
| `git help`           | Open Git help                    |
| `git help config`    | Read configuration documentation |
| `git --help`         | Show Git help options            |

```bash
sudo pacman -S git

git --version
which git
```

## **2. Git identity setup**

Git needs your identity to identify who created a commit.

| Command                                              | Use                                 |
| ---------------------------------------------------- | ----------------------------------- |
| `git config --global user.name "Your Name"`          | Set your global username            |
| `git config --global user.email "email@example.com"` | Set your global email               |
| `git config user.name "Your Name"`                   | Set username for current repository |
| `git config user.email "email@example.com"`          | Set email for current repository    |
| `git config --global user.name`                      | Check configured username           |
| `git config --global user.email`                     | Check configured email              |

**Example:**

```bash
git config --global user.name "Mahfuz"
git config --global user.email "your-email@example.com"
```

**Important:** Use the email associated with your GitHub account, or a GitHub-provided private email if you want to hide your personal email.

## **3. Git configuration scope**

Git supports three main configuration levels.

| Scope   | Command               | Applies to                  |
| ------- | --------------------- | --------------------------- |
| System  | `git config --system` | All users on the computer   |
| Global  | `git config --global` | Your user account           |
| Local   | `git config --local`  | Current repository          |
| Default | `git config`          | Local repository by default |

Examples:

```bash
# System configuration
sudo git config --system core.editor nano

# Global configuration
git config --global core.editor nano

# Local configuration
git config --local user.name "Mahfuz"
```

Configuration files:

```bash
/etc/gitconfig                 # System
~/.gitconfig                   # Global
repository/.git/config         # Local
```

**Check configuration:**

```bash
git config --list
git config --list --show-origin
git config --global --list
git config --local --list
```

`--show-origin` displays which configuration file supplied each setting.

## **4. Default branch setup**

Git needs a default branch name when creating a new repository.

```bash
git config --global init.defaultBranch main
```

Other useful commands:

| Command                 | Use                                         |
| ----------------------- | ------------------------------------------- |
| `git branch`            | List local branches                         |
| `git branch -M main`    | Rename current branch to main               |
| `git branch -m old new` | Rename a branch                             |
| `git branch -a`         | List all local and remote-tracking branches |

Check the default branch configuration:

```bash
git config --global init.defaultBranch
```

## **5. Git editor setup**

Git sometimes opens a text editor when creating commits or resolving merge messages.

```bash
git config --global core.editor nano
```

Other examples:

```bash
git config --global core.editor vim
git config --global core.editor "code --wait"
```

| Editor        | Use                    |
| ------------- | ---------------------- |
| `nano`        | Simple terminal editor |
| `vim`         | Terminal-based editor  |
| `code --wait` | Visual Studio Code     |

## **6. Git line ending setup**

Different operating systems handle line endings differently.

| Command         | Use                                        |
| --------------- | ------------------------------------------ |
| `core.autocrlf` | Configure automatic line-ending conversion |
| `core.safecrlf` | Check potentially unsafe conversions       |

Linux configuration:

```bash
git config --global core.autocrlf input
```

This converts CRLF to LF when committing but does not automatically convert LF to CRLF when checking out.

You can also use:

```bash
git config --global core.safecrlf warn
```

## **7. Git color setup**

Make Git terminal output easier to read.

```bash
git config --global color.ui auto
```

| Command                               | Use                         |
| ------------------------------------- | --------------------------- |
| `git config --global color.ui auto`   | Automatically enable colors |
| `git config --global color.ui always` | Always enable colors        |
| `git config --global color.ui false`  | Disable colors              |

## **8. Git aliases setup**

Aliases allow you to create shortcuts for frequently used commands.

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.last "log -1 HEAD"
```

After configuring:

| Normal command    | Alias      |
| ----------------- | ---------- |
| `git status`      | `git st`   |
| `git checkout`    | `git co`   |
| `git branch`      | `git br`   |
| `git commit`      | `git ci`   |
| `git log -1 HEAD` | `git last` |

Check aliases:

```bash
git config --global --get-regexp alias
```

## **9. GitHub connection setup**

GitHub is a hosting platform for Git repositories.

You can connect using HTTPS or SSH.

### **A. HTTPS setup**

Example:

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

When GitHub requires authentication for pushing, use a Personal Access Token or an appropriate credential manager. Your normal GitHub account password is not accepted for Git HTTPS authentication.

Optional credential helper:

```bash
git config --global credential.helper store
```

Security warning

`store` saves credentials unencrypted in your home directory. Avoid it if possible.

You can use a secure credential manager instead.

### **B. SSH setup (recommended)**

SSH allows you to authenticate with GitHub using an SSH key.

**Step 1: Generate SSH key**

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
```

**Step 2: Start SSH agent**

```bash
eval "$(ssh-agent -s)"
```

**Step 3: Add SSH key**

```bash
ssh-add ~/.ssh/id_ed25519
```

**Step 4: Copy public key**

```bash
cat ~/.ssh/id_ed25519.pub
```

Copy the displayed public key.

**Step 5: Add key to GitHub**

Open GitHub:

Settings → SSH and GPG keys → New SSH key.

Paste your public key.

**Step 6: Test connection**

```bash
ssh -T git@github.com
```

If authentication is successful, GitHub will identify your account.

Important

&#x20;Never share your private key (`id_ed25519`). Only upload the `.pub` public key.

## **10. Repository initialization setup**

When starting a new project, initialize Git inside its folder.

```bash
mkdir my-project
cd my-project

git init
```

| Command                               | Use                                      |
| ------------------------------------- | ---------------------------------------- |
| `git init`                            | Initialize a new repository              |
| `git init -b main`                    | Initialize with main branch              |
| `git status`                          | Check repository status                  |
| `git rev-parse --show-toplevel`       | Show repository root directory           |
| `git rev-parse --is-inside-work-tree` | Check whether you're inside a repository |

## **11. Remote repository setup**

Remote means a repository hosted somewhere else, such as GitHub.

```bash
git remote add origin https://github.com/USERNAME/REPOSITORY.git
```

| Command                             | Use                         |
| ----------------------------------- | --------------------------- |
| `git remote`                        | List remote names           |
| `git remote -v`                     | Show remote URLs            |
| `git remote add origin URL`         | Add remote repository       |
| `git remote set-url origin URL`     | Change remote URL           |
| `git remote remove origin`          | Remove remote               |
| `git remote rename origin upstream` | Rename remote               |
| `git fetch origin`                  | Download remote information |
| `git push -u origin main`           | Push main and set upstream  |

Example using SSH:

```bash
git remote add origin git@github.com:USERNAME/REPOSITORY.git

git push -u origin main
```

## **12. Git ignore setup**

A `.gitignore` file tells Git which files and folders should not be tracked.

Create it:

```bash
touch .gitignore
```

Example:

```gitignore
# Python
__pycache__/
*.pyc
.venv/
venv/

# Environment files
.env

# VS Code
.vscode/

# Linux
.Trash-*/

# Temporary files
*.tmp
```

Useful commands:

```bash
git check-ignore -v filename
git status --ignored
```

- `git check-ignore`: Find out why a file is ignored.
- `git status --ignored`: Show ignored files.

Note: `.gitignore` does not automatically untrack files that Git already tracks.

## **13. Git credential and security setup**

| Command                                                        | Use                                 |
| -------------------------------------------------------------- | ----------------------------------- |
| `git config --global credential.helper cache`                  | Temporarily cache HTTPS credentials |
| `git config --global credential.helper 'cache --timeout=3600'` | Cache credentials for one hour      |
| `git config --global --unset credential.helper`                | Remove configured credential helper |
| `git config --global commit.gpgsign true`                      | Enable commit signing by default    |
| `git config --global --unset user.name`                        | Remove global username              |
| `git config --global --unset user.email`                       | Remove global email                 |

For SSH, you can also use an SSH agent to manage loaded keys.

## **14. Git configuration reset and removal**

| Command                                       | Use                              |
| --------------------------------------------- | -------------------------------- |
| `git config --global --unset KEY`             | Remove a global setting          |
| `git config --local --unset KEY`              | Remove a local setting           |
| `git config --global --unset-all KEY`         | Remove all values for a setting  |
| `git config --global --edit`                  | Edit global configuration        |
| `git config --local --edit`                   | Edit repository configuration    |
| `git config --global --replace-all KEY VALUE` | Replace all values for a setting |

Example:

```bash
git config --global --unset alias.st
```

This removes the `st` alias.

## **15. Complete recommended Git setup for CachyOS**

These are the commands I recommend running once on your computer.

```bash
# 1. Install Git
sudo pacman -S git

# 2. Set identity
git config --global user.name "Mahfuz"
git config --global user.email "your-email@example.com"

# 3. Set default branch
git config --global init.defaultBranch main

# 4. Set editor
git config --global core.editor nano

# 5. Configure line endings
git config --global core.autocrlf input

# 6. Enable colors
git config --global color.ui auto

# 7. Create useful aliases
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit

# 8. Check configuration
git config --list --show-origin
```

Replace the name and email with your actual Git identity.

## **16. First Git project workflow**

After completing the setup, this is a typical workflow for a new project.

```bash

# Create project
mkdir my-project
cd my-project

# Initialize Git
git init

# Create a file
touch README.md

# Check status
git status

# Stage files
git add .

# Create first commit
git commit -m "Initial commit"

# Connect GitHub repository
git remote add origin git@github.com:USERNAME/my-project.git

# Push to GitHub
git push -u origin main

```

## **17. Important Git commands to learn next**

These are not initial setup commands, but they are essential for daily Git usage.

| Command                         | Purpose                              |
| ------------------------------- | ------------------------------------ |
| `git add .`                     | Stage all changes                    |
| `git add filename`              | Stage a specific file                |
| `git commit -m "message"`       | Save staged changes                  |
| `git log`                       | View commit history                  |
| `git diff`                      | View unstaged changes                |
| `git diff --staged`             | View staged changes                  |
| `git restore filename`          | Discard unstaged changes             |
| `git restore --staged filename` | Unstage a file                       |
| `git fetch`                     | Download remote updates              |
| `git pull`                      | Fetch and integrate remote changes   |
| `git push`                      | Upload local commits                 |
| `git switch -c branch-name`     | Create and switch branch             |
| `git merge branch-name`         | Merge a branch                       |
| `git stash`                     | Temporarily save uncommitted changes |
| `git tag`                       | Manage version tags                  |

## **18. Quick revision: Git setup checklist**

**Setup progress**

# **0/12**

Install Git
Configure username and email
Configure default branch
Configure text editor
Configure line endings
Enable terminal colors
Create useful aliases
Connect GitHub using SSH or HTTPS
Create a .gitignore file
Initialize a repository
Add a remote repository
Verify Git configuration
Reset checklist