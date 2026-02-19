import os
import shutil
from pathlib import Path

# Categories (you can add more)
CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".txt", ".md"},
    "Spreadsheets": {".xls", ".xlsx", ".csv"},
    "Code": {".py", ".cpp", ".c", ".java", ".js", ".html", ".css", ".json"},
    "Audio": {".mp3", ".wav", ".m4a"},
    "Videos": {".mp4", ".mov", ".mkv"},
    "Archives": {".zip", ".rar", ".7z"},
}

def get_category(ext: str) -> str:
    ext = ext.lower()
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "Others"

def organize_folder(folder_path: str) -> None:
    folder = Path(folder_path).expanduser().resolve()

    if not folder.exists() or not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    moved = 0
    skipped = 0

    for item in folder.iterdir():
        # Skip directories
        if item.is_dir():
            skipped += 1
            continue

        category = get_category(item.suffix)
        target_dir = folder / category
        target_dir.mkdir(exist_ok=True)

        target_path = target_dir / item.name

        # If file with same name already exists, rename safely
        if target_path.exists():
            stem = item.stem
            ext = item.suffix
            count = 1
            while True:
                new_name = f"{stem}_{count}{ext}"
                target_path = target_dir / new_name
                if not target_path.exists():
                    break
                count += 1

        shutil.move(str(item), str(target_path))
        moved += 1

    print(f"Done! Moved: {moved} files | Skipped folders: {skipped}")

if __name__ == "__main__":
    print("Smart File Organizer")
    path = input("Enter folder path (example: ~/Downloads): ").strip()
    organize_folder(path)

