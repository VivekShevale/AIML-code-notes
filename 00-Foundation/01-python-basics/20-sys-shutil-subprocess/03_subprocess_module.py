"""
Topic: subprocess Module (Run Other Programs)
---------------------------------------------
subprocess.run() starts another program, waits for it, and returns a CompletedProcess:

    result = subprocess.run(["git", "--version"], capture_output=True, text=True)
    result.returncode      # 0 = success
    result.stdout          # what the program printed
    result.stderr          # its error output

| Argument             | Effect                                                   |
|----------------------|----------------------------------------------------------|
| [cmd, arg1, arg2]    | pass the command as a LIST (safe: no shell involved)     |
| capture_output=True  | collect stdout/stderr instead of printing them           |
| text=True            | str instead of bytes                                     |
| check=True           | raise CalledProcessError when returncode != 0            |
| timeout=seconds      | raise TimeoutExpired if it takes too long                |
| input="text"         | send text to the program's standard input                |
| cwd="folder"         | run in another working directory                         |

To work the same on Windows and Linux, most examples run Python itself:
[sys.executable, "-c", "python code"].
"""

import shlex
import shutil
import subprocess
import sys

PY = sys.executable

# 1. Run a command and capture its output
result = subprocess.run([PY, "-c", "print('Hello from a child process')"], capture_output=True, text=True)
print(result.returncode)                # 0
print(result.stdout.strip())            # Hello from a child process

# 2. Arguments are passed safely as separate list items
result = subprocess.run([PY, "-c", "import sys; print(sys.argv[1:])", "Ramesh", "two words"],
                        capture_output=True, text=True)
print(result.stdout.strip())            # ['Ramesh', 'two words']

# 3. Return codes and stderr
result = subprocess.run([PY, "-c", "import sys; print('bad input', file=sys.stderr); sys.exit(3)"],
                        capture_output=True, text=True)
print(result.returncode, result.stderr.strip())   # 3 bad input

# 4. check=True: turn a failure into an exception
try:
    subprocess.run([PY, "-c", "raise SystemExit(1)"], check=True)
except subprocess.CalledProcessError as e:
    print("Failed with code", e.returncode)       # Failed with code 1

# 5. timeout: stop programs that hang
try:
    subprocess.run([PY, "-c", "import time; time.sleep(10)"], timeout=1)
except subprocess.TimeoutExpired as e:
    print(f"Timed out after {e.timeout}s")        # Timed out after 1.0s

# 6. input=: send data to the program's stdin
result = subprocess.run([PY, "-c", "import sys; print(sys.stdin.read().upper())"],
                        input="suresh and yogesh", capture_output=True, text=True)
print(result.stdout.strip())            # SURESH AND YOGESH

# 7. A real program: check it exists first with shutil.which
if shutil.which("git"):
    out = subprocess.run(["git", "--version"], capture_output=True, text=True)
    print(out.stdout.strip())           # e.g. git version 2.49.0.windows.1
else:
    print("git is not installed")

# 8. Program not found
try:
    subprocess.run(["program-that-does-not-exist"])
except FileNotFoundError:
    print("FileNotFoundError: program not found")  # FileNotFoundError: program not found

# 9. Why NOT shell=True with user input (command injection)
user_input = "notes.txt & echo HACKED"          # imagine this came from a user
# DANGEROUS:  subprocess.run(f"type {user_input}", shell=True)
#   the shell sees TWO commands: "type notes.txt" AND "echo HACKED"
# SAFE: a list passes the whole value as ONE argument, nothing else runs
result = subprocess.run([PY, "-c", "import sys; print(sys.argv[1])", user_input], capture_output=True, text=True)
print("Received as one argument:", result.stdout.strip())   # Received as one argument: notes.txt & echo HACKED

# shlex.split turns a command string into a safe list (Linux-style quoting)
print(shlex.split('python train.py --name "Ram Kumar" --epochs 5'))
# ['python', 'train.py', '--name', 'Ram Kumar', '--epochs', '5']
