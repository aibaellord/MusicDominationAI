"""
Desktop Application Main Entry Point
Main entry point for Ultimate System desktop application.
"""

import sys
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

from .desktop_app import DesktopApp

logger = logging.getLogger(__name__)


def main():
    """Main entry point for desktop application"""
    try:
        logger.info("Starting Ultimate System Desktop Application...")
        
        app = DesktopApp()
        app.run()
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error starting application: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

