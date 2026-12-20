# Pre-start Day 2 (20 Dec 2026): Python, Git, networking, security

Detailed answers to Q9-Q16 and Q25-Q32. Each question has a short answer, the details, commands to try on your own CachyOS, and a self-check.

**How to use this file:** read one answer, close the file, then explain it in your own words. Run the "Try it" commands. They are safe (they only read information or work in `/tmp`), unless a note says otherwise. A few need an internet connection.

---

## Q9. Programming languages and where Python fits

**Short answer:** A programming language is a precise way to give instructions to a computer. Python is a high-level, interpreted language known for being easy to read and quick to write.

**Details**
- **Machine code:** a CPU only understands binary instructions. Writing those by hand is painful, so we write in languages that humans can read and use tools to translate them.
- **Low-level vs high-level:**
  - Low-level (assembly, C): close to the hardware, fast, but you manage many details yourself.
  - High-level (Python, JavaScript): hides hardware details, so you write less code and get fewer low-level bugs.
- **Compiled languages** (C, C++, Rust, Go): a compiler translates the whole program into machine code **before** it runs. The result is a fast executable file. You must compile again after changes.
- **Interpreted languages** (Python, JavaScript, bash): an interpreter reads and executes the code when you run it, so you can test ideas immediately.
- **The reality is a bit more subtle:** the main Python implementation (CPython) first compiles your code to **bytecode**, then a virtual machine runs that. For beginners, "interpreted" is the useful mental model.
- **What makes Python popular:**
  - readable, with indentation instead of braces
  - dynamically typed (you do not declare variable types)
  - a huge standard library ("batteries included") and a huge ecosystem of third-party packages
  - works on Linux, macOS, and Windows
  - created by Guido van Rossum (first released in 1991)
- **Trade-off:** Python is slower than C or Rust at heavy computation, but for automation, scripting, and glue code, development speed matters more.
- **Python 3 only:** Python 2 reached end of life in 2020. On Arch, the `python` command is Python 3.

**Try it**
```zsh
python --version
python -c "print(2 + 3)"
python                # interactive mode (the REPL). Type: 10 * 7   then exit() to leave
```

**Check yourself:** What is the difference between a compiled and an interpreted language, and why is Python good for quick experiments?

---

## Q10. What Python is used for

**Short answer:** Python is used for automation, web backends, data and AI, security tools, and cloud/DevOps work. Security, DevOps, and cloud people use it because it is fast to write and has libraries for almost everything they touch.

**Details**
- **Main areas:**
  - **Automation and scripting:** renaming files, parsing logs, backups, reports.
  - **Web development:** Flask and Django build websites and APIs.
  - **Data science and AI:** pandas, NumPy, scikit-learn, PyTorch.
  - **Security:** many security tools are written in Python or have Python APIs (for example Scapy for packets). Pentesters write quick custom scripts.
  - **DevOps and cloud:** `boto3` controls AWS, Ansible is written in Python, and many CI/CD scripts are Python.
  - **Testing and scraping:** pytest, requests, BeautifulSoup.
- **Why it fits security, DevOps, and cloud work:**
  - **Glue language:** it connects tools, files, APIs, and servers with little code.
  - **Libraries for the jobs you will do:** `requests` (HTTP), `socket` (networking), `paramiko` (SSH), `re` (regex for logs), `hashlib` (hashing), `boto3` (AWS).
  - **Preinstalled on most Linux systems**, so scripts run almost everywhere.
  - **Quick to prototype:** a working tool in an hour instead of a day.
  - **Huge community:** nearly every problem has an answer online.
- **Career link:** job posts for security, DevOps, and cloud roles often list "Python scripting" as a core skill. Your plan teaches this step by step.

**Try it**
```zsh
python -c "import sys; print(sys.version)"
python -c "import os; print(os.listdir('.'))"
python -c "import socket; print(socket.gethostname())"
```

**Check yourself:** Name three libraries you will use in this roadmap and what each is for.

---

## Q11. Script vs program

**Short answer:** A script is a text file of instructions that an interpreter runs, usually to automate a task. "Program" is the general word for any software that runs. A script is also a program, so the difference is a matter of degree.

**Details**
- **Script:** typically short, runs through an interpreter (Python, bash), and automates something (back up files, parse a log). You can read it and edit it right away.
- **Program:** the broader term. It often means a larger application, or a compiled executable (for example a C program that has been turned into a binary).
- **The line is blurry.** A 5,000-line Python application is "a program" even though it is written in a scripting language. People say "script" for small, task-focused code.
- **Running a Python script:**
  ```zsh
  python hello.py          # run it through the interpreter
  ./hello.py               # run it directly (needs a shebang and execute permission)
  ```
- **Shebang:** the first line `#!/usr/bin/env python3` tells the system which interpreter to use. For bash scripts use `#!/usr/bin/env bash`.
- **Execute permission:** `chmod +x hello.py` lets you run the file with `./hello.py` (you learned `x` in Q18).
- **Why it matters:** in DevOps and security you will write many small scripts to automate repeated work, and later grow some into real tools.

**Try it**
```zsh
cd /tmp
printf '#!/usr/bin/env python3\nprint("Hello from a script")\n' > hello.py
python hello.py
chmod +x hello.py
./hello.py
rm hello.py
```

**Check yourself:** What two things must be true for `./hello.py` to work without typing `python` first?

---

## Q12. venv and why Arch blocks system-wide pip

**Short answer:** A virtual environment (`venv`) is an isolated folder with its own Python packages, so each project has its own dependencies. Arch blocks system-wide `pip install` so that pip does not clash with pacman and break system tools.

**Details**
- **The problem venv solves:**
  - Project A needs version 1 of a library and project B needs version 2. Installing both globally causes conflicts.
  - Installing random packages into the system Python can break system tools that depend on it.
- **What a venv is:** a folder (often `.venv`) containing a private copy of the Python interpreter link and a private `site-packages` directory. You "activate" it, and `python` and `pip` then refer to that folder only.
- **Basic workflow:**
  ```zsh
  python -m venv .venv                  # create it
  source .venv/bin/activate             # activate (the prompt usually changes)
  pip install requests                  # installs only inside .venv
  pip freeze > requirements.txt         # record dependencies
  deactivate                            # leave the environment
  # later, on another machine:
  pip install -r requirements.txt
  ```
- **Why Arch blocks global pip (PEP 668):**
  - Your system's Python is managed by **pacman**. If pip also writes files into the same place, the two tools can overwrite each other and leave a broken, inconsistent system.
  - So the distro marks the system Python as "externally managed". When you try `pip install something` outside a venv, pip refuses with an `externally-managed-environment` error.
- **Correct choices instead:**
  1. Use a **venv** for your own projects (the default for this roadmap).
  2. Use **pipx** for command-line tools you want available everywhere (`sudo pacman -S python-pipx`, then `pipx install toolname`). Each tool gets its own hidden venv.
  3. Use a pacman package when one exists (for example `python-requests`) if a system program needs it.
  4. Avoid `--break-system-packages`. The name is a warning.
- **Git habit:** never commit the venv folder. Your `.gitignore` already ignores `venv/` and `.venv/`. Commit `requirements.txt` instead.

**Try it**
```zsh
cd /tmp
python -m venv testenv
source testenv/bin/activate
which python            # points inside /tmp/testenv
pip list                # almost empty
deactivate
rm -rf testenv
```

**Check yourself:** Why is a typo-free `pip install` outside a venv rejected on Arch, and what are two safe alternatives?

---

## Q13. Git vs GitHub

**Short answer:** Git is a version control tool that runs on your computer. GitHub is a website that hosts Git repositories and adds collaboration features. Git works without GitHub.

**Details**
- **Git:**
  - A **distributed version control system**, created by Linus Torvalds in 2005 to manage the Linux kernel.
  - It records the history of your files as a series of snapshots (commits) so you can see what changed, when, and why, and go back.
  - Everything works locally and offline. Your whole history is on your machine.
- **GitHub:**
  - A company/service that hosts Git repositories online.
  - Adds: a web interface, **pull requests**, issues, code review, project boards, GitHub Actions (automation), and a public profile (your portfolio).
  - Alternatives: GitLab, Bitbucket, Codeberg. They all use Git underneath.
- **Why developers use version control:**
  - **History:** see every change and who made it.
  - **Undo:** return to an earlier working state.
  - **Collaboration:** many people work on the same project without overwriting each other.
  - **Branches:** try ideas safely, separate from the main code.
  - **Backup:** a remote copy protects against a dead laptop.
- **Three areas to understand:**
  1. **Working directory:** your files as you edit them.
  2. **Staging area:** changes you have chosen to include in the next commit (`git add`).
  3. **Repository:** the saved history (`git commit`).
- **Local vs remote:** your computer has the local repo; GitHub holds a remote called `origin`. `git push` sends commits up, `git pull` brings new ones down, `git clone` copies a repo.
- **Core commands:** `git init`, `git status`, `git add`, `git commit`, `git log`, `git diff`, `git push`, `git pull`, `git clone`.

**Try it** (inside your repo)
```zsh
cd /home/mahfuz0127/zero-to-devsecops
git status
git log --oneline | head -5
git remote -v
```

**Check yourself:** If GitHub went offline for a day, could you still commit your work? Why?

---

## Q14. What happens when you open a website

**Short answer:** Your browser looks up the site's IP address with DNS, connects to the server, sets up encryption, sends an HTTP request, receives the page, and draws it.

**Details**
- **Key vocabulary:**
  - **IP address:** the numeric address of a device on a network (for example `93.184.216.34`, or an IPv6 address).
  - **Domain name:** the human-friendly name (`example.com`).
  - **DNS (Domain Name System):** the "phone book" of the internet that turns names into IP addresses.
  - **Server:** a computer that waits for requests and answers them. **Client:** the one that asks (your browser).
  - **URL:** the full address, for example `https://example.com/page` (protocol, host, path).
- **Step by step:**
  1. **You enter the URL.** The browser splits it into protocol (`https`), host (`example.com`), and path.
  2. **DNS lookup.** The browser checks its own cache, then your system (`/etc/hosts` and the OS cache), then asks a DNS resolver (from your router/ISP or a public one). The resolver finds the answer by asking DNS servers (root, then the top-level domain, then the site's own authoritative server). You get an IP address.
  3. **TCP connection.** Your computer connects to that IP on port 443 using the TCP three-way handshake (SYN, SYN-ACK, ACK). Your packets travel across your home router (which uses NAT), your ISP, and many networks.
  4. **TLS handshake.** The browser and server agree on encryption. The server shows a **certificate** proving its identity, and both sides create session keys. This makes it HTTPS.
  5. **HTTP request.** The browser sends something like `GET /page HTTP/1.1` with headers.
  6. **The server responds.** A web server (nginx, for example) may pass the request to an application and a database, then returns a status code (`200 OK`, `404 Not Found`, ...) and the content (HTML).
  7. **The browser renders.** It reads the HTML, requests more files (CSS, JavaScript, images), runs scripts, and draws the page.
- **Real life adds more:** CDNs (copies of content near you), load balancers (spreading traffic over many servers), caching, and redirects.
- **Why it matters:** almost every networking and security topic in your roadmap (DNS, TCP, TLS, HTTP, firewalls, web attacks) is one step in this chain.

**Try it** (needs internet)
```zsh
getent hosts example.com            # DNS lookup: name to IP
cat /etc/hosts                      # local name overrides
cat /etc/resolv.conf                # which DNS server your system uses
ping -c 3 example.com               # reachability and round-trip time
curl -sI https://example.com | head # the HTTP response headers (status line first)
ip addr                             # your own IP addresses
```

**Check yourself:** Which step fails if DNS is broken but you can still ping `8.8.8.8`?

---

## Q15. Cybersecurity, CIA triad, ethical hacking

**Short answer:** Cybersecurity is protecting systems, networks, and data from unauthorized access and damage. The CIA triad (confidentiality, integrity, availability) is the framework for what you protect. Ethical hacking is testing security **with permission**.

**Details**
- **Cybersecurity** covers people, processes, and technology: securing computers, networks, applications, cloud systems, and the data on them.
- **Basic terms:**
  - **Asset:** something worth protecting (data, a server, an account).
  - **Threat:** something that could cause harm (an attacker, malware).
  - **Vulnerability:** a weakness (unpatched software, a weak password).
  - **Exploit:** a method that takes advantage of a vulnerability.
  - **Risk:** the chance and impact of a threat using a vulnerability.
- **The CIA triad:**

  | Goal | Meaning | Example protections | Example attack |
  |---|---|---|---|
  | **Confidentiality** | Only authorized people can see the data | encryption, access control, MFA | data breach, stolen passwords |
  | **Integrity** | Data is accurate and not changed without detection | hashes, digital signatures, permissions | tampering with a file or database |
  | **Availability** | Systems and data are usable when needed | backups, redundancy, DDoS protection | ransomware, denial of service |

- **Defense in depth:** use several layers (firewall, strong authentication, updates, monitoring) so one failure does not mean total failure. **Least privilege** (give only the access needed) supports this.
- **Ethical hacking vs illegal hacking:**
  - **Ethical (white hat):** you have **written permission**, a defined **scope** (what you may test), and rules of engagement. You report findings so they can be fixed. Examples: penetration testing jobs, bug bounty programs, CTF competitions, and legal labs like TryHackMe.
  - **Illegal (black hat):** accessing systems **without authorization**, even if you only "look around" or mean no harm. It is a crime in most countries, including Bangladesh.
  - **Grey area:** testing a site "to help" without permission is still unauthorized. Always get permission first.
- **Your rule for the next 6 months:** practice only on your own machines and authorized labs (TryHackMe, PortSwigger, OverTheWire, PicoCTF).

**Try it** (these show confidentiality and integrity ideas in your own system)
```zsh
ls -l /etc/passwd /etc/shadow       # shadow holds password hashes and is restricted
sha256sum /etc/hostname             # a fingerprint (hash) of a file
```

**Check yourself:** A ransomware attack that locks your files breaks which part of the CIA triad? What about someone secretly editing a bank record?

---

## Q16. Cloud computing, DevOps, servers

**Short answer:** Cloud computing is renting computing resources (servers, storage, databases, networking) over the internet and paying for what you use. DevOps is a way of working that joins development and operations through automation. A server is a computer that provides services to other computers.

**Details**
- **Cloud computing:**
  - Instead of buying and housing your own hardware, you rent it from a provider (AWS, Microsoft Azure, Google Cloud) and create resources in minutes.
  - **Features:** on-demand, scalable (grow or shrink), pay-as-you-go, available worldwide.
  - **Service models:**
    - **IaaS** (infrastructure): you rent virtual machines and networks (AWS EC2). You manage the OS and up.
    - **PaaS** (platform): you deploy code, the provider runs the platform.
    - **SaaS** (software): you just use the app (Gmail, Google Docs).
  - **Risks to know:** surprise bills if you forget running resources (set billing alerts), and **misconfiguration** (for example a publicly exposed storage bucket). In the cloud, security is a **shared responsibility**: the provider secures the infrastructure; you secure your configuration, data, and accounts.
- **DevOps:**
  - A culture and set of practices that break the wall between **developers** (who build software) and **operations** (who run it).
  - **Common practices:** automation, **CI/CD** (automatically build, test, and deploy code), **infrastructure as code** (servers defined in files, such as Terraform and Ansible), monitoring and logging, containers (Docker).
  - **DevSecOps** adds security to every step ("shift left", meaning find problems early), which is the direction of your repo's name.
- **Server vs your laptop:**

  | | Server | Laptop |
  |---|---|---|
  | Purpose | serve many clients over a network | serve one person |
  | Runs | 24/7, unattended | when you use it |
  | Interface | usually no GUI; managed through SSH | desktop and screen |
  | Hardware | built for reliability (redundant power, error-correcting memory) | built for portability |
  | Location | data center or cloud (often a VM) | with you |

  Any computer can act as a server. Your laptop can run a web server, but it is not designed to stay available.
- **Why it matters:** most of your future work (deploying apps, hardening servers, reading cloud logs) happens on remote Linux servers over SSH.

**Try it** (your laptop also runs services like a small server)
```zsh
uptime                                                 # how long the system has been running
nproc                                                  # number of CPU cores
free -h                                                # memory
systemctl list-units --type=service --state=running | wc -l   # services running right now
```

**Check yourself:** Name one thing you must secure yourself even when a cloud provider secures the data center.

---

## Q25. Python data types with examples

**Short answer:** A data type tells Python what kind of value something is. The basic ones are `int`, `float`, `str`, `bool`, `list`, `tuple`, `dict`, and `set`.

**Details**
- **The main types:**

  | Type | What it is | Example |
  |---|---|---|
  | `int` | whole number | `42` |
  | `float` | decimal number | `3.14` |
  | `str` | text | `"hello"` |
  | `bool` | true or false | `True`, `False` |
  | `list` | ordered, changeable collection | `["linux", "python", "git"]` |
  | `tuple` | ordered, **unchangeable** collection | `(3, 4)` |
  | `dict` | key-value pairs | `{"name": "Rafi", "age": 20}` |
  | `set` | unordered, no duplicates | `{1, 2, 3}` |
  | `NoneType` | "nothing" | `None` |

- **Mutable vs immutable:** lists, dicts, and sets can be changed after creation (mutable). Numbers, strings, and tuples cannot (immutable).
- **Indexing starts at 0:** `skills[0]` is the first item. (This is different from zsh arrays, which start at 1.)
- **Dictionary access:** by key, `profile["name"]`.
- **Check a type:** `type(value)`.
- **Convert between types:** `int("5")`, `str(10)`, `float("2.5")`, `list("abc")`.
- **Which to use:** a list for an ordered collection, a dict to look things up by name, a set to remove duplicates or test membership, a tuple for fixed values.

**Try it** (copy into `/tmp/types.py` and run `python /tmp/types.py`)
```python
age = 20                                  # int
price = 9.99                              # float
name = "Rafi"                             # str
is_student = True                         # bool
skills = ["linux", "python", "git"]       # list
point = (3, 4)                            # tuple
profile = {"name": "Rafi", "age": 20}     # dict
unique = {1, 2, 2, 3}                     # set -> {1, 2, 3}
nothing = None

print(type(age), type(skills), type(profile))
print(skills[0], profile["name"])
print(unique)
print(int("5") + 1)
```

**Check yourself:** Which type would you use to store a student's name and age together, and why?

---

## Q26. Variable, function, loop

**Short answer:** A variable stores a value under a name. A function is reusable code you can call. A loop repeats code.

**Details**
- **Variable:** a name that refers to a value. Python figures out the type itself.
  - Everyday example: a labeled box. The label is `age`, the content is `20`.
  - ```python
    age = 20
    city = "Rajshahi"
    ```
  - Naming: use lowercase with underscores (`total_score`); names cannot start with a number.
- **Function:** a named block of code you write once and use many times. It can take inputs (parameters) and give back a result (`return`).
  - Everyday example: a coffee machine. Input: beans and water. Output: coffee. You do not rebuild the machine each time.
  - ```python
    def add(a, b):
        return a + b

    print(add(2, 3))    # 5
    ```
  - Functions keep code short, testable, and reusable. **Indentation (4 spaces) shows what is inside the function.**
- **Loop:** runs code repeatedly.
  - Everyday example: washing 10 dishes. You repeat the same action for each dish.
  - **`for` loop:** for each item in a collection or a range.
    ```python
    for i in range(3):
        print("round", i)       # prints 0, 1, 2
    ```
  - **`while` loop:** repeats as long as a condition is true. Be careful: if the condition never becomes false, it runs forever (stop it with Ctrl+C).
    ```python
    count = 0
    while count < 3:
        print("count", count)
        count += 1
    ```
- **Putting them together:** a function that uses a loop to sum numbers is the first real script most beginners write.
- **Also learn alongside:** conditions (`if`, `elif`, `else`) to make decisions.

**Try it** (save as `/tmp/basics.py` and run it)
```python
def total(numbers):
    result = 0
    for n in numbers:
        result += n
    return result

scores = [70, 85, 90]
print(total(scores))        # 245

count = 0
while count < 3:
    print("round", count)
    count += 1
```

**Check yourself:** What would happen if you forgot `count += 1` in the `while` loop?

---

## Q27. API and JSON

**Short answer:** An API is a defined way for one program to ask another program for data or actions. JSON is a simple text format commonly used to send that data.

**Details**
- **API (Application Programming Interface):** the "menu and order form" a program offers to others. You do not need to know how it works inside, only what you can ask for and what you get back.
- **Web APIs** use HTTP (from Q14 and Q29). A **request** has a method, a URL, headers, and sometimes a body. A **response** has a status code and a body.
- **Common HTTP methods:** `GET` (read), `POST` (create), `PUT`/`PATCH` (update), `DELETE` (remove).
- **Common status codes:**

  | Code | Meaning |
  |---|---|
  | 200 | OK |
  | 201 | Created |
  | 400 | Bad request (your input is wrong) |
  | 401 | Unauthorized (not logged in) |
  | 403 | Forbidden (logged in, not allowed) |
  | 404 | Not found |
  | 429 | Too many requests (rate limited) |
  | 500 | Server error |

- **REST API:** a common style where things are resources with URLs (`/users/5`) and you use the HTTP methods on them.
- **Authentication:** many APIs need an **API key** or token. **Never commit keys to Git or share them.** Store them in environment variables or a `.env` file that is in `.gitignore`.
- **JSON (JavaScript Object Notation):** a text format for structured data.
  ```json
  {
    "name": "Rafi",
    "age": 20,
    "skills": ["linux", "python"],
    "active": true,
    "manager": null
  }
  ```
  - Objects use `{}` with `"key": value` pairs; arrays use `[]`.
  - Keys must be in **double quotes**. Values can be strings, numbers, true/false, null, objects, or arrays.
  - It maps naturally onto Python: object to `dict`, array to `list`, true/false to `True`/`False`, null to `None`.
  - Python: `json.loads(text)` turns JSON text into Python data; `json.dumps(data)` turns Python data into JSON text.
- **Why it matters:** cloud services (AWS), security tools, and automation all talk through APIs and return JSON. Reading and writing JSON is a daily skill.

**Try it** (needs internet; GitHub's public API allows a limited number of requests without login)
```zsh
curl -s https://api.github.com/zen
curl -s https://api.github.com/users/torvalds | python -m json.tool | head -15
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/users/torvalds
```

**Check yourself:** What is the difference between status codes 401 and 403?

---

## Q28. Commit, branch, pull request

**Short answer:** A commit is a saved snapshot of your changes with a message. A branch is a separate line of work. A pull request is a request on GitHub to merge one branch into another, usually after review.

**Details**
- **Commit:**
  - A snapshot of the files you staged, plus a **message**, an **author**, a **timestamp**, and a unique ID (a hash like `a1b2c3d`).
  - Each commit points to the one before it, forming a history.
  - Flow: edit files, then `git add` (stage), then `git commit -m "message"`.
  - **Good messages** are short and say what and why: `Add port checker script`, not `stuff` or `update`. Your Day N commit pattern works well for a journal.
- **Branch:**
  - A lightweight pointer to a commit that moves forward as you commit. The default branch is usually `main`.
  - It lets you work on a feature or experiment without touching `main`.
  - Commands:
    ```zsh
    git branch                  # list branches
    git switch -c feature-x     # create and switch to a new branch
    git switch main             # go back to main
    git merge feature-x         # bring the branch's work into the current branch
    ```
  - **Merge conflicts** happen when two branches changed the same lines. You resolve them by hand (you will practice in Week 3).
- **Pull request (PR):**
  - A **GitHub feature** (called a merge request on GitLab), not a Git command.
  - You push a branch, then open a PR asking to merge it into `main`.
  - Teammates review the code, comment, and automated checks (tests, linters) run. After approval, it is merged.
  - It is how almost all teams and open-source projects collaborate. Even solo, a PR is a good way to practice and to keep `main` clean.
- **Typical flow:**
  ```
  branch -> commit(s) -> push branch -> open PR -> review -> merge into main
  ```

**Try it** (inside your repo)
```zsh
cd /home/mahfuz0127/zero-to-devsecops
git log --oneline | head -5        # recent commits
git branch                         # your branches
git show --stat HEAD               # what your latest commit changed
```

**Check yourself:** Why would a commit message like "stuff" cause trouble six months later?

---

## Q29. HTTP vs HTTPS, ports 22/80/443

**Short answer:** HTTP sends web traffic in plain text. HTTPS is HTTP protected by TLS encryption. A port is a number that identifies which service on a computer should receive the traffic: 22 is SSH, 80 is HTTP, and 443 is HTTPS.

**Details**
- **HTTP (HyperText Transfer Protocol):** the rules browsers and servers use to exchange web pages and data. On its own it is **not encrypted**, so anyone on the path (for example someone on the same Wi-Fi) can read or change the traffic, including passwords.
- **HTTPS:** HTTP running inside **TLS**. It gives you:
  - **Encryption:** others cannot read the data.
  - **Authentication:** a certificate, issued by a trusted certificate authority, proves you reached the real site.
  - **Integrity:** the data cannot be changed without detection.
- **The padlock does not mean "safe site".** It means the connection is encrypted and the certificate matches the domain. A phishing site can also have HTTPS.
- **Port:**
  - A number from 0 to 65535 that identifies a service on a device. Think of the IP address as a building's street address and the port as the apartment number.
  - The same computer can run an SSH server, a web server, and a database at once, each on its own port.
  - **Well-known ports:**

    | Port | Service |
    |---|---|
    | 22 | SSH (secure remote login) |
    | 53 | DNS |
    | 80 | HTTP |
    | 443 | HTTPS |
    | 25 | SMTP (email sending) |
    | 3306 | MySQL |
    | 5432 | PostgreSQL |

  - A client uses a temporary high-numbered port for its side of the connection.
- **TCP and UDP:** ports exist for both. TCP is reliable and ordered (web, SSH). UDP is faster and has no guarantee (DNS queries, streaming).
- **Security link:** every open (listening) port is something an attacker can try to talk to. This is why you close unused ports and use firewalls.

**Try it**
```zsh
ss -tuln                                  # ports your machine is listening on
curl -sI http://example.com | head -3     # plain HTTP
curl -sI https://example.com | head -3    # HTTPS
getent services ssh                       # prints: ssh 22/tcp
getent services https                     # prints: https 443/tcp
```

**Check yourself:** Why is it risky to log in to a website over plain HTTP on public Wi-Fi?

---

## Q30. SSH and key-based login

**Short answer:** SSH (Secure Shell) is an encrypted protocol for logging in to and running commands on a remote computer. Key-based login proves who you are with a cryptographic key pair instead of a password, which is safer.

**Details**
- **What SSH does:**
  - Remote command-line access to servers (default port 22).
  - Secure file transfer (`scp`, `sftp`, `rsync` over SSH).
  - Encrypted **tunnels** to reach services safely.
  - It replaced older, unencrypted tools like `telnet`.
- **Password login problems:** passwords can be guessed, reused, phished, or brute-forced by bots (servers on the internet get such attempts constantly).
- **Key-based login:**
  - You create a **key pair**: a **private key** (secret, stays on your computer) and a **public key** (safe to share).
  - You put the public key on the server (in `~/.ssh/authorized_keys`).
  - When you connect, the server challenges you, and your computer proves it holds the private key **without ever sending it**.
  - Because the key is long and random, guessing it is practically impossible. Servers can then **disable password login completely**.
- **Protect your private key:**
  - Never share it, upload it, or commit it to Git.
  - Add a **passphrase** so a stolen file is still protected.
  - Permissions must be strict: `~/.ssh` should be `700` and private keys `600`, or SSH refuses to use them (this is the permission skill from Q18).
  - `ssh-agent` can remember an unlocked key for your session.
- **Host verification:** the first time you connect, SSH shows the server's **fingerprint** and asks you to confirm. It then remembers it in `~/.ssh/known_hosts`. If the fingerprint later changes, SSH warns you, because someone might be impersonating the server.
- **Your own experience:** GitHub uses the same mechanism. When you set up your key for `git@github.com`, you created a key pair, gave GitHub the public key, and kept the private key.
- **Why it matters:** for the rest of this roadmap (and your career) you will manage Linux servers and cloud machines over SSH. You will practice it formally in Week 11.

**Try it**
```zsh
ssh -V                                   # SSH version
ls -l ~/.ssh                             # your keys; private ones should be -rw-------
ssh-keygen -l -f ~/.ssh/id_ed25519_devsecops.pub   # the fingerprint of a public key (use your own key filename)
ssh -T git@github-devsecops              # test GitHub login if you set up that nickname
```

**Check yourself:** Why is it safe to give GitHub your public key but not your private key?

---

## Q31. Firewall and VPN

**Short answer:** A firewall filters network traffic using rules about what may come in or go out. A VPN creates an encrypted tunnel between your device and another network. They solve different problems.

**Details**
- **Firewall:**
  - Looks at traffic (source and destination IP, port, protocol, direction) and **allows or blocks** it according to rules.
  - **Common approach:** deny all incoming traffic by default, then allow only what is needed (for example SSH on port 22 and HTTPS on 443).
  - **Stateful firewalls** remember connections, so replies to traffic you started are allowed automatically.
  - **Types:**
    - **Host firewall:** runs on one machine (Linux: `nftables`, with friendlier tools such as `ufw` or `firewalld`; the older `iptables` interface exists too).
    - **Network firewall:** a device or service between networks (a router, a corporate appliance).
    - **Cloud firewall:** for example **AWS security groups**, which control traffic to cloud machines.
  - **Limits:** a firewall does not stop an attack that comes through an allowed port (for example a vulnerability in your web app), and it does not stop malware you invite in.
- **VPN (Virtual Private Network):**
  - Your device builds an **encrypted tunnel** to a VPN server. Your traffic travels through that tunnel before reaching the rest of the internet.
  - **Common uses:**
    - **Remote access:** employees reach a company's internal network from home.
    - **Protection on untrusted networks:** shields your traffic from others on public Wi-Fi.
    - **Changing your apparent location** (the destination sees the VPN server's IP).
  - **Common protocols:** WireGuard, OpenVPN, IPsec.
  - **Limits:** a VPN is **not anonymity**. The VPN provider can see your traffic (unless it is HTTPS-encrypted), and a VPN does not protect you from phishing or malware.
- **Firewall vs VPN:** a firewall controls **what traffic is allowed**. A VPN **protects and routes traffic** through an encrypted path. Many setups use both.
- **Your plan:** you configure a firewall in Week 12 and study VPN concepts in Week 13.

**Try it** (read-only; do not change rules yet)
```zsh
sudo nft list ruleset | head -20          # current nftables rules (may be empty)
systemctl status ufw                      # a firewall service, if it is installed
ip addr | grep -E "wg|tun"                # shows VPN interfaces if you have any
```

**Check yourself:** Public Wi-Fi at a cafe: which would help more against someone snooping on your traffic, a firewall or a VPN? What would a firewall protect against instead?

---

## Q32. Encryption vs hashing

**Short answer:** Encryption scrambles data so only someone with the key can read it, and it can be reversed. Hashing turns data into a fixed-length fingerprint that cannot be reversed. Encryption keeps secrets; hashing checks integrity and stores passwords safely.

**Details**
- **Encryption:**
  - Uses an algorithm and a **key** to turn **plaintext** into **ciphertext**. With the right key you decrypt it back.
  - **Symmetric encryption:** the same key encrypts and decrypts (**AES**). Fast, good for lots of data. The challenge is sharing the key safely.
  - **Asymmetric encryption:** a **key pair**. What the public key encrypts, only the private key decrypts (**RSA**, **ECC**). Slower, used to exchange keys and for signatures.
  - **Used in:** HTTPS/TLS, SSH, disk encryption, messaging apps, VPNs.
- **Hashing:**
  - A **one-way function**: the same input always gives the same output (the **hash** or digest), the output has a fixed length, and you cannot practically turn a hash back into the input.
  - A tiny change in the input produces a completely different hash.
  - **Used for:**
    - **Integrity:** compare the hash of a downloaded file with the published one to confirm it was not changed.
    - **Password storage:** a site stores the hash of your password, not the password itself. For passwords use slow, salted algorithms like **bcrypt**, **scrypt**, or **Argon2**, not plain SHA-256.
    - **Digital signatures** and version control (Git uses hashes for commits).
  - **Algorithms:** SHA-256 and SHA-3 are in use. **MD5 and SHA-1 are broken** for security purposes.
- **Comparison:**

  | | Encryption | Hashing |
  |---|---|---|
  | Reversible? | Yes, with the key | No |
  | Needs a key? | Yes | No (salt is optional extra data) |
  | Output length | about the size of the input | fixed |
  | Purpose | confidentiality | integrity and verification |
  | Example | AES file encryption | SHA-256 of a file |

- **Two common mix-ups:**
  - **"Encrypting" passwords** is the wrong approach. Hash them (with a salt and a slow algorithm). If you encrypt, anyone with the key can recover every password.
  - **Encoding is not encryption.** Base64 just changes the representation and anyone can decode it with no key.

**Try it**
```zsh
echo -n "hello" | sha256sum          # 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
echo -n "hello!" | sha256sum         # one character added: a completely different hash
echo -n "hello" | base64             # encoding (reversible by anyone)
echo aGVsbG8= | base64 -d            # decodes back to: hello

# Encryption: you choose a password; the file is unreadable without it
cd /tmp
echo "my secret note" | openssl enc -aes-256-cbc -pbkdf2 -salt -out secret.enc
cat secret.enc | head -c 40; echo                       # unreadable ciphertext
openssl enc -d -aes-256-cbc -pbkdf2 -in secret.enc      # asks for the password, prints the note
rm secret.enc
```

**Check yourself:** A website says "we encrypt your password and can email it to you if you forget it". Why is that a red flag?

---

## Quick summary

| # | Topic | One-line takeaway |
|---|---|---|
| 9 | Programming languages | Compiled vs interpreted; Python is high-level and readable |
| 10 | What Python is for | Automation, web, data, security, DevOps and cloud scripting |
| 11 | Script vs program | A script is a program run by an interpreter; blurry line |
| 12 | venv and pip | Isolate project packages; Arch blocks global pip to protect pacman |
| 13 | Git vs GitHub | Git tracks history locally; GitHub hosts and collaborates |
| 14 | Website journey | DNS, TCP, TLS, HTTP request, response, render |
| 15 | Cybersecurity | CIA triad; ethical hacking needs permission |
| 16 | Cloud, DevOps, server | Rented resources; dev and ops joined by automation; servers serve |
| 25 | Data types | int, float, str, bool, list, tuple, dict, set |
| 26 | Variable, function, loop | A named value, reusable code, repeated code |
| 27 | API and JSON | Programs talk over HTTP; JSON is the data format |
| 28 | Commit, branch, PR | Snapshot, parallel line of work, request to merge |
| 29 | HTTP/HTTPS, ports | Plain vs encrypted; 22 SSH, 80 HTTP, 443 HTTPS |
| 30 | SSH keys | Key pair beats passwords; never share the private key |
| 31 | Firewall and VPN | Filter traffic vs encrypted tunnel |
| 32 | Encryption vs hashing | Reversible secret vs one-way fingerprint |
