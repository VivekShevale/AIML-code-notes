# Virtual Environments and requirements.txt

## Why a Virtual Environment?
Every project needs its **own isolated set of packages**.
Project A may need `pandas 1.5` while project B needs `pandas 2.2`. Installing both globally causes conflicts.
A virtual environment (venv) is a folder holding a private Python + packages for **one project**.

## Option 1: venv (built into Python)
```sh
python -m venv .venv               # create the environment in folder .venv

.venv\Scripts\activate             # activate (Windows)
source .venv/bin/activate          # activate (Linux / macOS)

pip install requests pandas        # installs ONLY inside .venv
pip list                           # see installed packages
deactivate                         # leave the environment
```

## Option 2: uv (modern, very fast)
`uv` is a Rust-based replacement for `pip` + `venv` (10–100x faster).
```sh
pip install uv                     # one-time install

uv venv                            # create .venv
uv pip install requests            # install into .venv
uv pip install -r requirements.txt

# Project workflow
uv init my-project                 # creates pyproject.toml
uv add requests pandas             # add dependency + install
uv run main.py                     # run inside the env (no activate needed)
```

## requirements.txt
A plain text file listing a project's dependencies so anyone can recreate the environment.
```text
requests==2.32.3
pandas>=2.0
python-dotenv
```
```sh
pip freeze > requirements.txt      # save current env's packages
pip install -r requirements.txt    # install everything from the file
```

> Always add `.venv/` to `.gitignore`. Commit `requirements.txt`, never the venv folder.
