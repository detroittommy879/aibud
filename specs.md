# CLI Tools Updater UI - Project Specifications and Plan

This document outlines the specifications, setup instructions, and phased development plan for the "CLI Tools Updater UI" project. The app is a PySide6-based Python application that runs in the system tray on Windows, monitoring for updates to npm packages, generic apps, or other information lists (AI-related updater tool). Currently, it features a basic system tray icon with a right-click menu to open a dialog showing fake updates with checkboxes.

The plan is structured as a checklist for AI agents (or developers) to follow, with phases for implementation, testing, and iteration. Each phase includes actionable steps, expected outcomes, and verification commands.

## Project Overview

- **Name**: cli-tools-updater-ui
- **Description**: A system tray application for monitoring and managing updates to AI-related tools, npm packages, and other resources. It will eventually be installable via `uv` or `pipx`.
- **Tech Stack**: Python 3.8+, PySide6 for GUI, uv for dependency management.
- **Current Features**:
  - System tray icon (default icon for now).
  - Right-click menu with "Open Updates" to launch a dialog.
  - Dialog with a list of fake updates using `QListWidget` with checkable items.
  - "Quit" option in the menu.
- **Future Features** (Phased):
  - Real update detection (e.g., via npm CLI, APIs for AI tools).
  - Installation/upgrade actions for selected updates.
  - Notifications via `QSystemTrayIcon.showMessage()`.
  - Packaging for distribution (e.g., PyInstaller for standalone exe).
- **Directory Structure** (Initial):
  ```
  .
  ├── pyproject.toml          # Project metadata and dependencies
  ├── main.py                 # Entry point with app logic
  ├── useful-docs/            # Documentation for libraries (e.g., PySide6 system tray)
  │   └── pyside6_system_tray.md
  ├── specs.md                # This plan file
  └── README.md               # (To be created: Project overview and quick start)
  ```

## Setup Instructions

To set up the development environment using `uv` (recommended for fast Python package management):

1. **Install uv** (if not already installed):

   ```
   # On Windows (PowerShell)
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Or download from https://docs.astral.sh/uv/getting-started/installation/.

2. **Create and activate virtual environment**:

   ```
   uv venv
   # Activate (Windows)
   .\.venv\Scripts\activate
   ```

3. **Install dependencies** (editable install for development):

   ```
   uv sync --dev
   # Or for editable: uv pip install -e .
   ```

4. **Run the application**:

   - Direct run (from activated venv):
     ```
     python main.py
     ```
   - Or via script entry point (after install):
     ```
     cli-tools-updater-ui
     ```
   - The app will appear in the system tray. Right-click to open the updates dialog.

5. **Build/Package** (for distribution, future phase):
   ```
   uv build  # Creates wheel/sdist
   pipx install dist/cli_tools_updater_ui-0.1.0-py3-none-any.whl  # Install via pipx
   ```

## Development Plan Checklist

Use this checklist to track progress. Mark items as `[x]` when complete. Test after each phase.

### Phase 1: Basic Setup and Skeleton (Completed)

- [x] Set up `pyproject.toml` with build system (hatchling), project metadata, PySide6 dependency, and console script entry point.
- [x] Create `main.py` with:
  - QApplication and QSystemTrayIcon setup.
  - Context menu with "Open Updates" and "Quit".
  - Dialog (`QDialog`) with QLabel, checkable QListWidget for fake updates, and QPushButton to close.
- [x] Fetch and save PySide6 docs (QSystemTrayIcon focus) to `useful-docs/pyside6_system_tray.md`.
- [x] Verify: Run `python main.py` – System tray icon appears, menu works, dialog opens with fake list.

### Phase 2: Enhance UI and Basic Functionality

- [ ] Add a custom icon (e.g., create or source a .ico/.png file for tray).
  - Update `tray_icon = QSystemTrayIcon(QIcon("path/to/icon.png"), app)`.
  - Test: Icon displays in tray.
- [ ] Implement checkbox handling: On dialog close, log or store selected updates (e.g., via a list or file).
  - Connect a button (e.g., "Apply Updates") to process checked items.
  - Test: Select items, click apply – Console output shows selections.
- [ ] Add tooltip and balloon message on tray activation.
  - Connect `tray_icon.activated.connect()` signal.
  - Use `tray_icon.showMessage()` for notifications.
  - Test: Double-click tray – Message appears.

### Phase 3: Integrate Update Detection

- [ ] Add real update checking (e.g., subprocess for `npm outdated` or API calls).
  - Use `QTimer` for periodic checks (e.g., every 30 min).
  - Populate list dynamically with real data.
  - Test: Run app, simulate update – Dialog shows real/fake mixed data.
- [ ] Handle different update types: npm packages, generic apps (e.g., via GitHub API), AI info lists.
  - Modularize with classes (e.g., UpdateChecker).
  - Test: Mock APIs – Different sections in dialog.

### Phase 4: Actions and Persistence

- [ ] Implement update actions: Install/upgrade selected items (e.g., `subprocess.run(["npm", "install", ...])`).
  - Run in background thread to avoid UI freeze (`QThread`).
  - Show progress via dialog or notifications.
  - Test: Select fake update – Simulates install, shows success/error.
- [ ] Add settings/config: Save preferences (e.g., check intervals) to JSON file.
  - Use `QSettings` for cross-platform config.
  - Test: Change setting – Persists across runs.

### Phase 5: Testing and Packaging

- [ ] Unit/Integration Tests:
  - Use pytest: Test dialog creation, menu actions, update logic.
  - Add `pytest` to dev dependencies in pyproject.toml.
  - Run: `uv run pytest`.
- [ ] Cross-platform Testing: Verify on Windows (focus), test tray on Linux/Mac if possible.
- [ ] Packaging: Create standalone exe with PyInstaller.
  - Add `pyinstaller` spec: `pyinstaller --onefile --windowed main.py`.
  - Test: Run exe – App launches without Python install.
- [ ] Documentation: Expand README.md with setup/run instructions, screenshots.

### Phase 6: Advanced Features and Deployment

- [ ] Background monitoring with notifications for new updates.
- [ ] Error handling: Graceful failures (e.g., no tray available → fallback window).
- [ ] Distribution: Publish to PyPI (`uv publish`), or GitHub Releases for exe.
- [ ] Security: Validate updates, user confirmations for installs.

## Verification and Testing Commands

- **Full Setup Test**:
  ```
  uv venv && .\.venv\Scripts\activate && uv sync && python main.py
  ```
  - Expected: App runs, tray icon visible, dialog opens without errors.
- **Dependency Check**: `uv pip list` – PySide6 installed.
- **Build Test**: `uv build` – Wheel created in dist/.
- **Lint/Format**: (Future) Add ruff/black: `uv run ruff check .`.
- **Edge Cases**: Test with no tray available (should exit), empty updates list.

## Questions for Clarity (If Needed)

- What specific npm packages or AI tools should be monitored initially?
- Preferences for update sources (e.g., npm CLI, specific APIs)?
- Desired icon or UI theme?
- Timeline or priorities for phases?

Update this file as phases complete. Commit changes to Git for version control.
