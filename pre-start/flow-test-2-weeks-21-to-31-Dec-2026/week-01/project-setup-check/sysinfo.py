"""system.py - print basic information about my system."""

import platform  # It lets your code check details about the operating system, machine, and Python version it is running on.
import sys  # It gives your code access to the Python runtime and interpreter environment.


def get_os_info():
    """Return the OS name and the kernel version."""
    return platform.system(), platform.release()


def get_machine_info():
    """Return the CPU architecture and the computer's network name."""
    return platform.machine(), platform.node()


def get_python_version():
    """Return the Python version as text."""
    return platform.python_version()


def main():
    os_name, kernel = get_os_info()
    arch, hostname = get_machine_info()

    print("=== System Info ===")
    print(f"Full platform    : {platform.platform()}")
    print(f"Operating system : {os_name}")
    print(f"Kernel version   : {kernel}")
    print(f"Architecture     : {arch}")
    print(f"Hostname         : {hostname}")
    print(f"Python version   : {get_python_version()}")
    print(f"Python location  : {sys.executable}")
    print("===================")


main()
