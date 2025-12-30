# File Organizer

A simple, cross-platform Python application that automatically organizes files in a selected folder by categorizing them based on their file extensions. The tool uses a graphical interface to let you choose a folder and automatically sorts files into appropriate subfolders.

## Features

- 🗂️ **Automatic File Organization**: Automatically sorts files into categorized folders based on file extensions
- 🖥️ **Cross-Platform**: Works on Windows, macOS, and Linux
- 🎨 **User-Friendly GUI**: Simple graphical interface using Tkinter
- 📁 **Smart Categorization**: Organizes files into 7 main categories:
  - Images
  - Documents
  - Videos
  - Audio
  - Archives
  - Executables
  - Others
- 🔍 **Comprehensive Extension Support**: Supports 100+ file extensions across all categories
- ⚡ **Fast & Efficient**: Quick file organization with progress feedback
- 📦 **Standalone Executable**: Can be built into a standalone executable for easy distribution

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Installation

1. **Clone or download this repository**
   ```bash
   git clone git@github.com:bakri-alkhateeb-develops/file-organizer.git
   cd file_organizer
   ```

2. **No additional dependencies required!** The project uses only Python standard library modules.

## Usage

### Running from Source

Simply run the main script:

```bash
python main.py
```

or

```bash
python3 main.py
```

### How It Works

1. Run the script
2. A folder selection dialog will appear
3. Select the folder you want to organize
4. The script will automatically:
   - Scan all files in the selected folder
   - Create category folders (if they don't exist)
   - Move files to their appropriate folders based on extensions
   - Show a success message with the number of files organized

### Example

Before:
```
MyFolder/
├── photo.jpg
├── document.pdf
├── video.mp4
├── music.mp3
├── archive.zip
└── setup.exe
```

After:
```
MyFolder/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── document.pdf
├── Videos/
│   └── video.mp4
├── Audio/
│   └── music.mp3
├── Archives/
│   └── archive.zip
└── Executables/
    └── setup.exe
```

## Supported File Types

### Images (24 types)
`.png`, `.jpg`, `.jpeg`, `.jpe`, `.jfif`, `.gif`, `.bmp`, `.dib`, `.tiff`, `.tif`, `.webp`, `.svg`, `.ico`, `.heic`, `.heif`, `.raw`, `.cr2`, `.nef`, `.orf`, `.sr2`, `.psd`, `.ai`, `.eps`

### Documents (23 types)
`.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.pages`, `.xls`, `.xlsx`, `.csv`, `.ods`, `.numbers`, `.ppt`, `.pptx`, `.odp`, `.key`, `.md`, `.tex`, `.epub`, `.mobi`, `.azw`, `.azw3`

### Videos (14 types)
`.mp4`, `.avi`, `.mov`, `.wmv`, `.flv`, `.webm`, `.mkv`, `.m4v`, `.mpg`, `.mpeg`, `.3gp`, `.ogv`, `.vob`, `.ts`, `.m2ts`

### Audio (14 types)
`.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a`, `.opus`, `.amr`, `.aiff`, `.au`, `.ra`, `.mid`, `.midi`

### Archives (15 types)
`.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`, `.xz`, `.iso`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.cab`, `.ace`, `.arc`

### Executables (14 types)
`.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.app`, `.bat`, `.cmd`, `.sh`, `.run`, `.bin`, `.apk`, `.ipa`

### Others
Any file with an extension not listed above will be placed in the "Others" folder.

## Building Executables

You can create standalone executables that don't require Python to be installed.

### Windows

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Build the executable:
   ```bash
   pyinstaller --onefile --windowed --name "FileOrganizer" main.py
   ```

3. Find your executable in the `dist` folder: `dist\FileOrganizer.exe`

### macOS / Linux

1. Install PyInstaller:
   ```bash
   pip3 install pyinstaller
   ```

2. Build the executable:
   ```bash
   pyinstaller --onefile --windowed --name "FileOrganizer" main.py
   ```

3. Find your executable in the `dist` folder: `dist/FileOrganizer`

**Note:** On macOS, you may need to allow the app to run in System Preferences > Security & Privacy.

## Project Structure

```
file_organizer/
├── main.py              # Main application entry point
├── extensions.py         # File extension definitions and categorization logic
├── README.md            # This file
└── Test/                # Example test folder (optional)
    ├── Images/
    ├── Documents/
    ├── Videos/
    ├── Audio/
    ├── Archives/
    ├── Executables/
    └── Others/
```

## How It Works

1. **Main Script (`main.py`)**:
   - Creates a hidden Tkinter root window
   - Opens a folder selection dialog
   - Calls the organization function with the selected path
   - Shows success/error messages

2. **Extensions Module (`extensions.py`)**:
   - Defines lists of file extensions for each category
   - Contains the `get_extension_to_folder()` function that maps extensions to folder names
   - Returns "Others" for unrecognized extensions

3. **Organization Process**:
   - Scans all files (not directories) in the selected folder
   - Determines the category based on file extension
   - Creates category folders if they don't exist
   - Moves files to their appropriate folders
   - Handles errors gracefully

## Important Notes

- ⚠️ **Files are moved, not copied**: The original files are moved to the organized folders. Make sure you have backups if needed.
- 📂 **Only files are organized**: Subdirectories are not processed or moved.
- 🔄 **Existing folders**: If category folders already exist, files will be moved into them.
- 🚫 **No undo**: There's no built-in undo feature. Use with caution on important folders.

## Customization

You can easily customize the file organization by modifying `extensions.py`:

- Add new extensions to existing categories
- Create new categories by adding new extension lists and updating the `get_extension_to_folder()` function
- Change folder names by modifying the return values in `get_extension_to_folder()`

## Troubleshooting

### "No module named 'tkinter'"
- **Windows**: Usually included with Python. Reinstall Python and make sure to check "tcl/tk" during installation.
- **Linux**: Install tkinter: `sudo apt-get install python3-tk` (Ubuntu/Debian) or `sudo yum install python3-tkinter` (CentOS/RHEL)
- **macOS**: Usually included with Python. If missing, install via Homebrew: `brew install python-tk`

### Permission Errors
- Make sure you have read/write permissions for the folder you're trying to organize
- On Linux/macOS, you may need to run with appropriate permissions

### Files Not Moving
- Check if files are locked by another application
- Ensure you have write permissions in the destination folder
- Check the console output for specific error messages

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Author

Created as a simple file organization utility.

---

**Enjoy organizing your files!** 🎉

