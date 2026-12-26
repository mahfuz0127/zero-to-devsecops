"""check_tools.py - check that the tools O need are installed"""

import shutil  # shell utilities

tools = ["python", "git", "ssh", "zsh", "code", "yay"]


def is_installed(name):
    return shutil.which(name) is not None
    """Return true if the program is found in path"""


for tool in tools:
    if is_installed(tool):
        print(f"[ok] ____ {tool} found at {shutil.which(tool)}")
    else:
        print(f"[missing] {tool}")
