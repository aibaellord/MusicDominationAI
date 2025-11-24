"""
Desktop App
Desktop wrapper for Ultimate System using PyQt6.
"""

from __future__ import annotations

import sys
import logging
from typing import Optional
from pathlib import Path

try:
    from PyQt6.QtWidgets import QApplication, QMainWindow, QSystemTrayIcon, QMenu, QMessageBox
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    from PyQt6.QtCore import QUrl, Qt, QTimer
    from PyQt6.QtGui import QIcon, QAction
    PYQT6_AVAILABLE = True
except ImportError:
    PYQT6_AVAILABLE = False
    # Fallback to basic window if PyQt6 not available
    try:
        from tkinter import Tk, Frame
        TKINTER_AVAILABLE = True
    except ImportError:
        TKINTER_AVAILABLE = False

from .web_dashboard import WebDashboard

logger = logging.getLogger(__name__)


class DesktopApp:
    """
    Desktop Application wrapper for Ultimate System.
    
    Features:
    - Embedded web browser for dashboard
    - System tray integration
    - Auto-start on boot option
    - Background server management
    """
    
    def __init__(self):
        """Initialize Desktop App"""
        self.dashboard = WebDashboard(port=8080)
        self.app = None
        self.window = None
        self.tray_icon = None
        
        logger.info("Desktop App initialized")
    
    def create_app(self):
        """Create Qt application"""
        if not PYQT6_AVAILABLE:
            if TKINTER_AVAILABLE:
                return self._create_tkinter_app()
            else:
                raise ImportError("Neither PyQt6 nor tkinter available. Please install PyQt6.")
        
        self.app = QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        
        # Create main window
        self.window = QMainWindow()
        self.window.setWindowTitle("Ultimate System")
        self.window.setGeometry(100, 100, 1400, 900)
        
        # Create web view
        web_view = QWebEngineView()
        web_view.setUrl(QUrl("http://127.0.0.1:8080"))
        self.window.setCentralWidget(web_view)
        
        # Create system tray
        self._create_system_tray()
        
        # Start dashboard in background
        self.dashboard.start_background()
        
        # Wait a moment for server to start
        QTimer.singleShot(1000, lambda: web_view.reload())
        
        return self.app
    
    def _create_tkinter_app(self):
        """Create tkinter app as fallback"""
        root = Tk()
        root.title("Ultimate System")
        root.geometry("1400x900")
        
        # Note: tkinter doesn't have web view, would need to use webbrowser module
        # or embed a simple status display
        frame = Frame(root)
        frame.pack(fill="both", expand=True)
        
        import webbrowser
        import threading
        import time
        
        self.dashboard.start_background()
        
        def open_browser():
            time.sleep(2)
            webbrowser.open("http://127.0.0.1:8080")
        
        threading.Thread(target=open_browser, daemon=True).start()
        
        return root
    
    def _create_system_tray(self):
        """Create system tray icon"""
        if not PYQT6_AVAILABLE:
            return
        
        # Create tray icon
        self.tray_icon = QSystemTrayIcon(self.app)
        
        # Try to set icon (use default if icon file not found)
        icon_path = Path(__file__).parent / "static" / "icon.png"
        if icon_path.exists():
            self.tray_icon.setIcon(QIcon(str(icon_path)))
        else:
            # Use default system icon
            self.tray_icon.setIcon(self.app.style().standardIcon(
                self.app.style().StandardPixmap.SP_ComputerIcon
            ))
        
        # Create tray menu
        tray_menu = QMenu()
        
        # Show window action
        show_action = QAction("Show", self.app)
        show_action.triggered.connect(self.window.show)
        tray_menu.addAction(show_action)
        
        # Hide window action
        hide_action = QAction("Hide", self.app)
        hide_action.triggered.connect(self.window.hide)
        tray_menu.addAction(hide_action)
        
        tray_menu.addSeparator()
        
        # Quit action
        quit_action = QAction("Quit", self.app)
        quit_action.triggered.connect(self.quit)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self._tray_icon_activated)
        self.tray_icon.show()
        
        # Show notification
        self.tray_icon.showMessage(
            "Ultimate System",
            "System is running",
            QSystemTrayIcon.MessageIcon.Information,
            2000
        )
    
    def _tray_icon_activated(self, reason):
        """Handle tray icon activation"""
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            if self.window.isVisible():
                self.window.hide()
            else:
                self.window.show()
                self.window.raise_()
                self.window.activateWindow()
    
    def quit(self):
        """Quit application"""
        if self.tray_icon:
            self.tray_icon.hide()
        
        if self.window:
            self.window.close()
        
        if self.app:
            self.app.quit()
    
    def run(self):
        """Run the desktop application"""
        app = self.create_app()
        if PYQT6_AVAILABLE:
            self.window.show()
            sys.exit(app.exec())
        elif TKINTER_AVAILABLE:
            app.mainloop()

