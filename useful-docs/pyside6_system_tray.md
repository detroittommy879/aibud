# PySide6 QSystemTrayIcon Documentation

This file contains documentation snippets fetched from Context7 MCP for PySide6, focusing on QSystemTrayIcon for system tray functionality.

## QSystemTrayIcon API Overview

The QSystemTrayIcon class provides an icon for an application in the system tray.

### Properties

- icon: The system tray icon
- toolTip: The tooltip for the system tray entry
- visible: Whether the system tray entry is visible

### Methods

- **init**(): Constructor for QSystemTrayIcon.
- contextMenu(): Returns the context menu associated with the icon.
- geometry(): Returns the geometry of the system tray icon.
- icon(): Returns the current icon.
- isVisible(): Returns true if the system tray entry is visible, false otherwise.
- setContextMenu(QMenu): Sets the context menu for the system tray icon.
- setIcon(QIcon): Sets the icon for the system tray entry.
- setToolTip(str): Sets the tooltip for the system tray entry.
- toolTip(): Returns the tooltip for the system tray entry.

### Slots

- hide(): Hides the system tray icon.
- setVisible(bool): Sets the visibility of the system tray icon.
- show(): Shows the system tray icon.
- showMessage(str, str, QSystemTrayIcon.MessageIcon = QSystemTrayIcon.NoIcon, int = 0): Shows a message in the system tray.

### Signals

- activated(QSystemTrayIcon.ActivationReason): Emitted when the system tray icon is activated by the user.
- messageClicked(): Emitted when a message shown by showMessage() is clicked.

### Static Functions

- isSystemTrayAvailable(): Returns true if the system tray is available on the system, false otherwise.
- supportsMessages(): Returns true if the system tray supports showing messages, false otherwise.

## Constructor Details

- **init**([_parent=None]): Constructs a QSystemTrayIcon object with the given parent. The icon is initially invisible.
- **init**(_icon_[, _parent=None]): Constructs a QSystemTrayIcon object with the given icon and parent. The icon is initially invisible.

## Additional Methods

- isSystemTrayAvailable() -> bool: Checks if a system tray is present on the user's desktop.
- show(): Makes the system tray icon visible.
- hide(): Hides the system tray entry.
- showMessage(title: str, msg: str, icon: MessageIcon = MessageIcon.NoIcon, msecs: int = 0): Displays a status notification message.
- setContextMenu(menu: QMenu): Provides a context menu for the icon.
- activated(reason: ActivationReason): Signal emitted when the user activates the system tray icon.
- contextMenu() -> QMenu: Returns the current context menu for the system tray entry.
- geometry() -> QRect: Returns the geometry of the system tray icon in screen coordinates.
- icon() -> QIcon: Returns the system tray icon.
- setIcon(icon: QIcon): Sets the system tray icon.
- toolTip() -> str: Returns the tooltip for the system tray entry.
- setToolTip(tooltip: str): Sets the tooltip for the system tray entry.
- isVisible() -> bool: Returns whether the system tray entry is visible.
- setVisible(visible: bool): Sets the visibility of the system tray entry.

### ActivationReason Enum

- Unknown = 0
- Context = 1
- DoubleClick = 2
- Trigger = 3
- MiddleClick = 4

### MessageIcon Enum

- NoIcon = 0
- Information = 1
- Warning = 2
- Critical = 3

## Example: Basic System Tray Setup

```python
from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QAction
from PySide6.QtGui import QIcon

# Assuming 'self' is a QWidget or QObject
tray_icon = QSystemTrayIcon(QIcon("path/to/icon.png"), self)

menu = QMenu()
quit_action = QAction("Quit", self)
menu.addAction(quit_action)

tray_icon.setContextMenu(menu)
tray_icon.show()

# Connect signals, e.g., for quit_action.triggered.connect(self.quit_app)
```

## System Tray Icon Menu Setup Example

```python
self._tray_icon_menu = QMenu(self)
self._tray_icon_menu.addAction(self._minimize_action)
self._tray_icon_menu.addAction(self._maximize_action)
self._tray_icon_menu.addAction(self._restore_action)
self._tray_icon_menu.addSeparator()
self._tray_icon_menu.addAction(self._quit_action)

self._tray_icon = QSystemTrayIcon(self)
self._tray_icon.setContextMenu(self._tray_icon_menu)
```

## Additional Notes

- QSystemTrayIcon enables applications to display icons in system trays, show status information, use balloon messages, and provide pop-up menus.
- supportsMessages() -> bool: Returns true if the system tray supports balloon messages.
- For icons, QIcon class provides scalable icons in different modes and states.
- System tray availability: isSystemTrayAvailable() checks if the system tray is present.

Source: Aggregated from Qt for Python documentation (PySide6).
