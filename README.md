# PDF Security Remover

A modern Python GUI application to remove owner restrictions (printing, copying, etc.) from PDF files.  
**Note**: The PDF files must be openable without a password. This tool removes *permissions*, not the *open password*.

## Features
- **Modern UI**: Built with `customtkinter`.
- **Drag & Drop**: Simply drag your PDF file onto the window.
- **Fast**: Uses `pikepdf` (QPDF) for efficient processing.
- **Standalone**: Can be built into a portable `.exe`.

## Dependencies
- Python 3.x
- `customtkinter`
- `pikepdf`
- `tkinterdnd2`

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```
2. Install dependencies:
   ```bash
   pip install customtkinter pikepdf tkinterdnd2 pyinstaller
   ```

## Usage
Run the application script:
```bash
python main.py
```
1. Click **Select PDF File** or **Drag & Drop** a PDF file onto the window.
2. If the file is valid, click **Remove Security**.
3. A new file ending in `_unlocked.pdf` will be created in the same directory.

## Building the Executable
To package the application into a single standalone `.exe` file:

```bash
python -m PyInstaller --noconfirm --onefile --windowed --name "PDFUnlocker" --collect-all customtkinter --collect-all tkinterdnd2 main.py
```

The output executable will be located in the `dist/` folder.

## License
[Your License Here]
