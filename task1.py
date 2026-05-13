import argparse
import shutil
from pathlib import Path


def parse_arguments():
    """Parse command-line arguments: source and destination directories."""
    parser = argparse.ArgumentParser(description="Sort files by extension.")
    parser.add_argument("source", type=str, help="Source directory path")
    parser.add_argument("destination", type=str, nargs="?", default="dist",
                        help="Destination directory path (default: dist)")
    return parser.parse_args()


def get_extension(file: Path) -> str:
    """Return the file extension in lowercase, or 'no_extension' if none."""
    return file.suffix[1:].lower() if file.suffix else "no_extension"


def copy_file_to_dest(file: Path, dest: Path):
    """Copy a file into a subdirectory named after its extension."""
    target_dir = dest / get_extension(file)
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, target_dir / file.name)
    except PermissionError:
        print(f"Permission denied: {file}")
    except OSError as e:
        print(f"Error copying {file}: {e}")


def copy_files_recursive(src: Path, dest: Path):
    """Recursively traverses the source directory and copies files sorted by extension."""
    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_files_recursive(item, dest)
            elif item.is_file():
                copy_file_to_dest(item, dest)
    except PermissionError:
        print(f"Permission denied: {src}")
    except OSError as e:
        print(f"Error reading directory {src}: {e}")


def main():
    """Entry point: parses arguments, validates source directory and starts file sorting."""
    args = parse_arguments()
    src = Path(args.source)
    dest = Path(args.destination)

    if not src.exists() or not src.is_dir():
        print(f"Source directory '{src}' does not exist or is not a directory.")
        return

    dest.mkdir(parents=True, exist_ok=True)
    copy_files_recursive(src, dest)
    print(f"Files sorted into '{dest}'.")


if __name__ == "__main__":
    main()
