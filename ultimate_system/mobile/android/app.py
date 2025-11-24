"""
Ultimate System Android App
Main application class for Android mobile app.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup
import requests

from .standalone_backend import StandaloneBackend

logger = logging.getLogger(__name__)


class UltimateSystemApp(App):
    """
    Ultimate System Android Application.
    
    Supports both standalone and client modes.
    """
    
    def __init__(self, mode: str = "client", api_url: Optional[str] = None):
        """Initialize app"""
        super().__init__()
        self.mode = mode
        self.api_url = api_url or "http://127.0.0.1:8000"
        self.backend = None
        
        if mode == "standalone":
            self.backend = StandaloneBackend()
        
        logger.info(f"Ultimate System App initialized in {mode} mode")
    
    def build(self):
        """Build the app UI"""
        # Main layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Header
        header = Label(
            text='Ultimate System',
            size_hint_y=None,
            height=60,
            font_size=24,
            bold=True
        )
        main_layout.add_widget(header)
        
        # Mode indicator
        mode_label = Label(
            text=f'Mode: {self.mode.upper()}',
            size_hint_y=None,
            height=30,
            font_size=14
        )
        main_layout.add_widget(mode_label)
        
        # Status section
        status_label = Label(
            text='System Status',
            size_hint_y=None,
            height=30,
            font_size=18,
            bold=True
        )
        main_layout.add_widget(status_label)
        
        # Status display
        self.status_display = Label(
            text='Loading...',
            size_hint_y=None,
            height=100,
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        status_scroll = ScrollView()
        status_scroll.add_widget(self.status_display)
        main_layout.add_widget(status_scroll)
        
        # Command section
        command_label = Label(
            text='Execute Command',
            size_hint_y=None,
            height=30,
            font_size=18,
            bold=True
        )
        main_layout.add_widget(command_label)
        
        # Command input
        self.command_input = TextInput(
            hint_text='Enter command (e.g., control_reality)',
            size_hint_y=None,
            height=40,
            multiline=False
        )
        main_layout.add_widget(self.command_input)
        
        # Parameters input
        self.params_input = TextInput(
            hint_text='Parameters (JSON)',
            size_hint_y=None,
            height=80,
            multiline=True
        )
        main_layout.add_widget(self.params_input)
        
        # Execute button
        execute_btn = Button(
            text='Execute',
            size_hint_y=None,
            height=50
        )
        execute_btn.bind(on_press=self.execute_command)
        main_layout.add_widget(execute_btn)
        
        # Result display
        self.result_display = Label(
            text='',
            size_hint_y=None,
            height=150,
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        result_scroll = ScrollView()
        result_scroll.add_widget(self.result_display)
        main_layout.add_widget(result_scroll)
        
        # Load status
        self.load_status()
        
        return main_layout
    
    def load_status(self):
        """Load system status"""
        try:
            if self.mode == "standalone" and self.backend:
                status = self.backend.get_status()
            else:
                response = requests.get(f"{self.api_url}/api/v1/status", timeout=5)
                status = response.json()
            
            status_text = f"Total Systems: {status.get('total_systems', 'N/A')}\n"
            status_text += f"Total Use Cases: {status.get('total_use_cases', 'N/A')}\n"
            status_text += f"Synergy Amplification: {status.get('synergy_amplification', 0):.2f}x"
            
            self.status_display.text = status_text
            
        except Exception as e:
            self.status_display.text = f"Error loading status: {str(e)}"
            logger.error(f"Error loading status: {e}")
    
    def execute_command(self, instance):
        """Execute command"""
        command = self.command_input.text.strip()
        if not command:
            self.show_popup("Error", "Please enter a command")
            return
        
        params_text = self.params_input.text.strip()
        params = {}
        if params_text:
            try:
                params = json.loads(params_text)
            except json.JSONDecodeError:
                self.show_popup("Error", "Invalid JSON in parameters")
                return
        
        try:
            if self.mode == "standalone" and self.backend:
                result = self.backend.execute_command(command, params)
            else:
                response = requests.post(
                    f"{self.api_url}/api/v1/execute",
                    json={
                        "command": command,
                        "parameters": params
                    },
                    timeout=30
                )
                result = response.json()
            
            self.result_display.text = json.dumps(result, indent=2)
            
        except Exception as e:
            self.result_display.text = f"Error: {str(e)}"
            logger.error(f"Error executing command: {e}")
    
    def show_popup(self, title: str, message: str):
        """Show popup message"""
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.4)
        )
        popup.open()

