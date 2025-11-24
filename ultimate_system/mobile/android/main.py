"""
Android Main Entry Point
Main entry point for Android mobile application.
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
import logging

from .app import UltimateSystemApp
from .mode_selector import ModeSelector

logger = logging.getLogger(__name__)


def main():
    """Main entry point for Android app"""
    try:
        logger.info("Starting Ultimate System Android Application...")
        
        # Check if mode is already selected
        mode_selector = ModeSelector()
        mode = mode_selector.get_mode()
        
        if mode is None:
            # Show mode selection
            app = ModeSelector()
        else:
            # Start main app
            app = UltimateSystemApp(mode=mode)
        
        app.run()
        
    except Exception as e:
        logger.error(f"Error starting Android app: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()

