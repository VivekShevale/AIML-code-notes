"""
Practice: Folder Backup Script
------------------------------
Problem: Write a command-line tool that
1. takes a source folder and a destination folder (--source, --dest),
2. zips the source into   <dest>/<folder-name>_YYYYMMDD_HHMMSS.zip,
3. prints how many files were backed up and the archive size,
4. exits with code 1 and a clear message on stderr if the source folder doesn't exist.

Run without arguments for a demo (creates a temporary sample folder and cleans up):
    python backup_script.py
Run on a real folder:
    python backup_script.py --source ../08-files/data --dest backups
"""

import argparse
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path


def human_size(num_bytes: float) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def backup(source: Path, dest: Path) -> Path:
    if not source.is_dir():
        raise FileNotFoundError(f"source folder not found: {source}")
    dest.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = dest / f"{source.name}_{stamp}"
    return Path(shutil.make_archive(str(base), "zip", root_dir=source))


def run(source: Path, dest: Path) -> int:
    try:
        archive = backup(source, dest)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    n_files = sum(1 for p in source.rglob("*") if p.is_file())
    print(f"Backed up {n_files} files from '{source.name}'")
    print(f"Archive: {archive.name} ({human_size(archive.stat().st_size)})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Zip a folder into a timestamped backup.")
    parser.add_argument("--source", type=Path, help="folder to back up")
    parser.add_argument("--dest", type=Path, default=Path("backups"), help="where to save the zip")
    args = parser.parse_args()

    if args.source:
        return run(args.source, args.dest)

    # Demo mode: build a sample folder in a temp directory
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "ml_project"
        (src / "data").mkdir(parents=True)
        (src / "train.py").write_text("print('training')\n")
        (src / "data" / "students.csv").write_text("name,marks\nRajesh,88\nRamesh,76\nSuresh,91\n" * 50)
        code = run(src, Path(tmp) / "backups")
        # Backed up 2 files from 'ml_project'
        # Archive: ml_project_20261211_124531.zip (392.0 B)   (e.g., timestamp and size vary)

        print("\nMissing folder test:")
        run(Path(tmp) / "nope", Path(tmp) / "backups")      # Error: source folder not found: ...nope
    return code


if __name__ == "__main__":
    sys.exit(main())
