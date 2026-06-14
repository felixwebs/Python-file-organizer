# File Organizer

A simple Python script that automatically sorts files in a folder into subfolders — by file type, by date modified, or both.

## Features

- **Sort by type** — Images, Documents, Videos, Audio, Archives, Code, and Others
- **Sort by date** — groups files by the month they were last modified (e.g. `2026-06`)
- **Sort by type + date** — combines both (e.g. `Images/2026-06/`)
- No external libraries required — just Python's built-in `os`, `shutil`, and `datetime`

## How it works

The script is split into small, single-purpose functions:

| Function | What it does |
|---|---|
| `get_category()` | Looks up which category a file extension belongs to |
| `get_date_folder()` | Returns a `YYYY-MM` string based on a file's last modified date |
| `create_folder()` | Creates a folder if it doesn't already exist |
| `move_file()` | Moves a single file into a destination folder |
| `organize_by_type()` | Sorts all files by type |
| `organize_by_date()` | Sorts all files by date modified |
| `organize_by_type_and_date()` | Sorts files into Type/Date subfolders |

## Usage

```bash
python3 file_organizer.py
```

You'll be asked for:
1. The folder path you want to organize
2. How you'd like it organized (type / date / both)

## Example

Before:
```
Downloads/
├── photo.jpg
├── notes.txt
├── song.mp3
```

After choosing "type + date":
```
Downloads/
├── Images/2026-06/photo.jpg
├── Documents/2026-06/notes.txt
├── Audio/2026-06/song.mp3
```

## Customizing

To add more file types, edit the `FILE_CATEGORIES` dictionary at the top of `file_organizer.py`:

```python
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ...],
    "MyNewCategory": [".ext1", ".ext2"],
}
```

## Possible Improvements

- Add a `--dry-run` flag to preview changes without moving files
- Add command-line arguments instead of input prompts (using `argparse`)
- Add a config file for custom categories
- Write unit tests with `pytest`
