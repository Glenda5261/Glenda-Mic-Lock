# Glenda Mic Lock

**Glenda Mic Lock** is a lightweight Windows application designed to manage and lock microphone volume levels.

---

## Installation

### 1. Install uv

This project uses [uv](https://docs.astral.sh/uv/) for Python package and dependency management.

Download and install uv using the official installation guide:

- **Official Website:** https://docs.astral.sh/uv/
- **Installation Guide:** https://docs.astral.sh/uv/getting-started/installation/

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

After installation, restart your terminal and verify that uv is installed:

```powershell
uv --version
```

### 2. Download the Project

Download the project and navigate to its root directory:

```powershell
cd glenda-mic-lock
```

### 3. Install Project Dependencies

```powershell
uv sync
```

This command installs dependencies defined in `pyproject.toml` and `uv.lock`.

---

## Configuration

Glenda Mic Lock allows users to customize microphone settings through the `config.toml` configuration file.

After building the application, the configuration file is located at:

```text
dist/
└── Glenda Mic Lock/
    └── _internal/
        └── config.toml
```

Open `config.toml` with any text editor, such as Notepad, to customize the application settings.

You can configure the desired microphone volume level and other available application settings directly in this file.

**Important:**

- Close the application before editing the configuration file.
- Save the file after making changes.
- Restart the application to apply the updated settings.
- Do not rename or move the configuration file.

---

## Requirements

- Windows 10 / Windows 11
- Python
- uv
- Project dependencies

---

## Project Structure

```text
glenda-mic-lock/
│
├── assets/
│   └── icon.ico
│
├── src/
│   └── glenda_mic_lock/
│       ├── __init__.py
│       ├── config.toml
│       ├── lib_mic.py
│       └── main.py
│
├── Glenda Mic Lock.spec
├── glenda-mic-lock.spec
├── README.md
├── pyproject.toml
└── uv.lock
```

---

## Development

To run the application directly from the source code:

```powershell
uv run python src/glenda_mic_lock/main.py
```

---

## Build Executable (.exe)

This project uses **PyInstaller** to package the Python application into a standalone Windows executable.

### 1. Install PyInstaller

```powershell
uv add --dev pyinstaller
```

### 2. Build the Application

Execute the following command in PowerShell:

```powershell
uv run pyinstaller `
  --onedir `
  --clean `
  --name "Glenda Mic Lock" `
  --noconfirm `
  --noconsole `
  --icon "assets\icon.ico" `
  --paths src `
  --collect-submodules glenda_mic_lock `
  --collect-submodules comtypes `
  --add-data "src/glenda_mic_lock/config.toml;." `
  src/glenda_mic_lock/main.py
```

### 3. Build Options

| Option | Description |
|---|---|
| `--onedir` | Package the application into a directory containing the executable and required dependencies. |
| `--clean` | Clear PyInstaller cache before building. |
| `--name` | Set the output application name. |
| `--noconfirm` | Overwrite existing build output without confirmation. |
| `--noconsole` | Run without displaying a console window. |
| `--icon` | Set the application icon. |
| `--paths src` | Add the source directory to the module search path. |
| `--collect-submodules` | Include required Python submodules. |
| `--add-data` | Include additional application files, such as `config.toml`. |

### 4. Build Output

After a successful build, PyInstaller generates the following directories:

```text
glenda-mic-lock/
│
├── build/
│
└── dist/
    └── Glenda Mic Lock/
        ├── Glenda Mic Lock.exe
        └── _internal/
            ├── config.toml
            └── Required dependencies
```

**Executable Location:**

```text
dist/Glenda Mic Lock/Glenda Mic Lock.exe
```

**Important:** When distributing the application, provide the entire `Glenda Mic Lock` folder, including the `_internal` directory. Do not distribute the EXE file alone when using `--onedir`.

---

## Run at Windows Startup

To make Glenda Mic Lock start automatically whenever Windows starts, add the application to the Windows Startup folder.

### 1. Locate the Application

Navigate to the build output directory:

```text
dist/Glenda Mic Lock/
```

Locate:

```text
Glenda Mic Lock.exe
```

### 2. Open the Windows Startup Folder

Press `Win + R` on your keyboard.

Enter the following command:

```text
shell:startup
```

Press Enter to open the Windows Startup folder.

### 3. Create a Shortcut

1. Right-click `Glenda Mic Lock.exe`.
2. Select **Create shortcut**.
3. Copy the newly created shortcut.
4. Paste it into the Windows Startup folder opened earlier.

### 4. Verify Startup

Restart Windows or sign out and sign in again.

Glenda Mic Lock should now launch automatically when you log in to Windows.

**Important:**

- Keep the entire `Glenda Mic Lock` build folder in its original location.
- Do not move or delete the application files after creating the shortcut.
- Only place the shortcut in the Startup folder, not the EXE and its dependencies separately.
- If you want to disable automatic startup, simply remove the shortcut from the Startup folder.

---

## Technologies

- Python
- uv
- PyInstaller
- comtypes

---

**Glenda Mic Lock**  
*Developed for Windows.*
