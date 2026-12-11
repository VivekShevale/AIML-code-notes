# Installation and IDEs

## Installing Python
1. Download from **https://www.python.org/downloads/**
2. **Windows:** tick **"Add python.exe to PATH"** in the installer, then click *Install Now*.
3. **Linux / macOS:** usually pre-installed; otherwise `sudo apt install python3` or `brew install python`.

Verify the installation:
```sh
python --version      # Python 3.x.x   (use python3 on Linux/macOS)
pip --version         # package installer, comes with Python
```

Run Python in two ways:
```sh
python                # interactive shell (REPL): type code, see result instantly
>>> 2 + 3
5
>>> exit()

python hello.py       # run a script file
```

## Editors and IDEs
| Tool | Type | Best for |
|---|---|---|
| **IDLE** | Comes with Python | Absolute beginners, quick tests |
| **PyCharm Community** | Free full IDE | Pure Python projects, debugging, refactoring |
| **PyCharm Professional** | Paid IDE | Adds Django/Flask, databases, remote dev |
| **VS Code** | Free editor + Python extension | All-round: Python, web, notebooks, Git |
| **Spyder** | Scientific IDE (with Anaconda) | Data science, variable explorer like MATLAB |
| **Sublime Text** | Lightweight editor | Fast editing, plugins |
| **Notepad++** | Simple Windows editor | Small scripts, quick edits |
| **Jupyter Notebook / JupyterLab** | Browser notebooks | Data analysis, ML experiments, cell-by-cell runs |
| **Google Colab** | Cloud Jupyter | Free GPU, no install, sharing notebooks |

> Recommended: **VS Code** (install the *Python* and *Jupyter* extensions) for projects and **Colab** for GPU work.
