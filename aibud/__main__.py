#!/usr/bin/env python3
"""
AI Bud helper tool - System tray application.
"""
import sys
import os
import signal
from PySide6.QtWidgets import (
    QApplication, QSystemTrayIcon, QMenu, QDialog, QVBoxLayout,
    QLabel, QListWidget, QListWidgetItem, QPushButton
)
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import Qt, QTimer

def create_update_dialog():
    """Create a simple dialog with a list of fake updates and checkboxes."""
    dialog = QDialog()
    dialog.setWindowTitle("Available Updates")
    dialog.setFixedSize(400, 300)

    layout = QVBoxLayout()

    label = QLabel("Check updates to install:")
    layout.addWidget(label)

    list_widget = QListWidget()
    fake_updates = [
        "npm package: ai-toolkit v2.1.0",
        "Generic app: ML-optimizer v3.0",
        "Information list: New AI models available",
        "Other: Fake update 4"
    ]
    for update in fake_updates:
        item = QListWidgetItem(update)
        item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
        item.setCheckState(Qt.Unchecked)
        list_widget.addItem(item)

    layout.addWidget(list_widget)

    close_button = QPushButton("Close")
    close_button.clicked.connect(dialog.reject)
    layout.addWidget(close_button)

    dialog.setLayout(layout)
    return dialog

def main():
    # Allow Ctrl-C to work despite the Qt event loop
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    
    app = QApplication(sys.argv)
    
    # A more Qt-friendly way to handle signals
    timer = QTimer()
    timer.start(500)  # Check every 500ms
    timer.timeout.connect(lambda: None)  # Let Python process events

    if not QSystemTrayIcon.isSystemTrayAvailable():
        print("System tray not available, exiting.", file=sys.stderr)
        sys.exit(1)

    # Prevent the application from quitting when the last window is closed
    app.setQuitOnLastWindowClosed(False)

    # --- Create tray icon with proper path handling ---
    tray_icon = QSystemTrayIcon()
    # This correctly finds the icon relative to the script's location
    icon_path = os.path.join(os.path.dirname(__file__), "images", "tray_icon.png")
    
    print(f"Attempting to load icon from: {icon_path}")
    if os.path.exists(icon_path):
        tray_icon.setIcon(QIcon(icon_path))
        print("Icon set successfully.")
    else:
        print("Icon file not found! Using default.", file=sys.stderr)
        # Fallback to a standard icon if yours is not found
        tray_icon.setIcon(QApplication.style().standardIcon(QApplication.Style.SP_ComputerIcon))
        
    tray_icon.setToolTip("AI Bud Helper Tool")

    # --- Create context menu ---
    menu = QMenu()
    
    open_action = QAction("Open Updates")
    # We need to keep a reference to the dialog, otherwise it might be garbage collected
    # A simple way is to make it a child of the app or tray_icon, but for now we'll just show it.
    def show_dialog():
        dialog = create_update_dialog()
        dialog.exec()
    open_action.triggered.connect(show_dialog)
    menu.addAction(open_action)

    menu.addSeparator()

    quit_action = QAction("Quit")
    quit_action.triggered.connect(app.quit)
    menu.addAction(quit_action)

    tray_icon.setContextMenu(menu)
    tray_icon.show()
    print("AI Bud is running in the system tray.")

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
