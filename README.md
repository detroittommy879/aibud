# aibud

A PySide6-based Python application that runs in the system tray on Windows. It monitors for updates to AI-related tools, npm packages, generic apps, and information lists. Currently, it provides a basic interface with a system tray icon and a dialog showing fake updates with checkboxes.

**Renamed from CLI Tools Updater UI to aibud.**

## Features

- System tray icon with right-click menu.
- "Open Updates" action opens a dialog with a checkable list of fake updates (e.g., npm packages like ai-toolkit, AI models).
- "Quit" to close the app.
- Designed to be installable via `uv` or `pipx`.

## Quick Start

### Prerequisites

- Python 3.13+
- uv (for dependency management): Install via [uv docs](https://docs.astral.sh/uv/getting-started/installation/).

### Setup

1. Create and activate a virtual environment:

   ```
   uv venv
   # On Windows
   .venv\Scripts\activate
   ```

2. Install dependencies (editable mode for development):
   ```
   uv sync
   # Or for editable install: uv pip install -e .
   ```

### Run the App

- Direct run:
  ```
  python main.py
  ```
- Or via entry point (after install):
  ```
  aibud
  ```

python -m aibud

The app will appear in the system tray. Right-click the icon to open the menu and view the updates dialog.

## Development

- See `specs.md` for detailed plan, phases, and testing.
- Documentation in `useful-docs/` (e.g., PySide6 system tray info).
- Build for distribution: `uv build`.

## Future Enhancements

- Real update detection (npm, APIs).
- Install actions for selected updates.
- Notifications and persistence.
- Standalone executable via PyInstaller.

For issues or contributions, see the project plan in `specs.md`.
