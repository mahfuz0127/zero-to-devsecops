# `import` notes ---

## import `platform` Common Uses

`import platform` # It lets your code check details about the operating system, machine, and Python version it is running on.

- `platform.system()` — OS name (`'Windows'`, `'Linux'`, `'Darwin'`).
- `platform.release()` — OS release version.
- `platform.version()` — Full OS build/version string.
- `platform.platform()` — Combined OS + kernel/release summary string.
- `platform.machine()` — CPU architecture (`'x86_64'`, `'AMD64'`, `'aarch64'`).
- `platform.processor()` — Processor name string (often empty on Linux).
- `platform.node()` — Hostname of the machine.
- `platform.uname()` — Named tuple with `system`, `node`, `release`, `version`, `machine`.
- `platform.python_version()` — Python version string (e.g., `'3.13.1'`).
- `platform.python_implementation()` — Runtime name (`'CPython'`, `'PyPy'`).
- `platform.python_build()` / `platform.python_compiler()` — Build info and compiler used.
- `platform.libc_ver()` — Linux `glibc` / `musl` version info.
- `platform.freedesktop_os_release()` — Linux distro info from `/etc/os-release`.

## import `sys` Common Uses

`import sys` #It gives your code access to the Python runtime and interpreter environment.

- `sys.argv` — CLI arguments list (`sys.argv[0]` is script path).
- `sys.exit(code)` — Exit program (`0` = ok, non-zero or string = error).
- `sys.path` — Module search paths list (can append custom dirs).
- `sys.modules` — Dict of already-imported modules.
- `sys.stdin` / `sys.stdout` / `sys.stderr` — Standard I/O streams.
- `sys.version` / `sys.version_info` — Python version text and tuple.
- `sys.platform` — Platform tag (`'linux'`, `'win32'`, `'darwin'`).
- `sys.maxsize` — Largest index/int size for the pointer width.
- `sys.getsizeof(obj)` — Shallow memory size of an object in bytes.
- `sys.getrecursionlimit()` / `sys.setrecursionlimit(n)` — Read or change recursion depth limit.
- `sys.exc_info()` — Active exception tuple inside `except` blocks.
- `sys.settrace()` / `sys.setprofile()` — Hooks for debuggers and profilers.

## imoprt `shutil` Common Uses

`import shutil` loads Python's built-in shell utilities module. It handles high-level file and folder operations like copying, moving, deleting trees, checking disk space, and finding executables.

* `shutil.copy(src, dst)` — Copy file contents and permissions (keeps metadata if dst is a folder).
* `shutil.copy2(src, dst)` — Copy file plus timestamps/metadata.
* `shutil.copytree(src, dst)` — Copy an entire folder recursively.
* `shutil.move(src, dst)` — Move or rename a file or folder.
* `shutil.rmtree(path)` — Delete a folder and everything inside it.
* `shutil.disk_usage(path)` — Total, used, and free space (named tuple in bytes).
* `shutil.which(cmd)` — Find the path to an installed command (like git or ffmpeg).
* `shutil.make_archive(...)` / `shutil.unpack_archive(...)` — Create or extract ZIP/TAR archives.