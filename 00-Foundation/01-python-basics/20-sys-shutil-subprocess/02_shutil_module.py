"""
Topic: shutil Module (High-Level File Operations)
-------------------------------------------------
`os` and `pathlib` handle single files and paths. `shutil` handles bigger jobs:

| Function                         | Does                                              |
|----------------------------------|---------------------------------------------------|
| copy(src, dst)                   | copy file contents (+ permissions)                |
| copy2(src, dst)                  | copy + metadata (modification time)               |
| copytree(src, dst)               | copy a whole folder recursively                   |
| move(src, dst)                   | move or rename a file/folder                      |
| rmtree(path)                     | delete a folder and EVERYTHING inside (no undo!)  |
| make_archive(base, "zip", root)  | create a .zip / .tar.gz of a folder               |
| unpack_archive(file, dst)        | extract an archive                                |
| disk_usage(path)                 | total, used, free bytes                           |
| which("git")                     | full path of a program, or None                   |

Everything below runs inside a temporary folder that is deleted at the end.
"""

import shutil
import tempfile
import time
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)

    # Set up a small project folder to work with
    project = root / "project"
    (project / "data").mkdir(parents=True)
    (project / "notes.txt").write_text("Rajesh's ML notes")
    (project / "data" / "train.csv").write_text("x,y\n1,2\n")
    (project / "data" / "test.csv").write_text("x,y\n3,4\n")

    # 1. copy vs copy2
    old = project / "notes.txt"
    time.sleep(0.01)
    shutil.copy(old, root / "copy.txt")
    shutil.copy2(old, root / "copy2.txt")
    print((root / "copy.txt").read_text())                  # Rajesh's ML notes
    same_time = (root / "copy2.txt").stat().st_mtime == old.stat().st_mtime
    print("copy2 kept the modification time:", same_time)   # copy2 kept the modification time: True

    # Copy into a folder: the file keeps its name
    backups = root / "backups"
    backups.mkdir()
    shutil.copy(old, backups)
    print([p.name for p in backups.iterdir()])              # ['notes.txt']

    # 2. copytree: copy a whole folder (optionally skip some files)
    shutil.copytree(project, root / "project_copy", ignore=shutil.ignore_patterns("test.csv"))
    print(sorted(p.name for p in (root / "project_copy" / "data").iterdir()))   # ['train.csv']

    # 3. move: rename or move files and folders
    shutil.move(root / "copy.txt", root / "renamed.txt")
    shutil.move(root / "renamed.txt", backups)
    print(sorted(p.name for p in backups.iterdir()))        # ['notes.txt', 'renamed.txt']

    # 4. rmtree: delete a folder with everything inside (permanent!)
    shutil.rmtree(root / "project_copy")
    print((root / "project_copy").exists())                 # False

    # 5. make_archive: zip a folder
    zip_path = shutil.make_archive(str(root / "project_backup"), "zip", root_dir=project)
    print(Path(zip_path).name)                              # project_backup.zip
    print(shutil.get_archive_formats()[:3])                 # e.g. [('bztar', "bzip2'ed tar-file"), ('gztar', "gzip'ed tar-file"), ('tar', 'uncompressed tar file')]

    # 6. unpack_archive: extract it again
    restored = root / "restored"
    shutil.unpack_archive(zip_path, restored)
    print(sorted(str(p.relative_to(restored)).replace("\\", "/") for p in restored.rglob("*")))
    # ['data', 'data/test.csv', 'data/train.csv', 'notes.txt']

    # 7. disk_usage
    total, used, free = shutil.disk_usage(root)
    print(f"Disk: {total / 1e9:.0f} GB total, {free / 1e9:.0f} GB free")   # e.g. Disk: 512 GB total, 128 GB free

    # 8. which: is a program installed?
    print(shutil.which("python") is not None)               # True
    print(shutil.which("program-that-does-not-exist"))      # None

print("Temp folder removed:", not root.exists())            # Temp folder removed: True
