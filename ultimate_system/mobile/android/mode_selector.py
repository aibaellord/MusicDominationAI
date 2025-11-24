"""
Mode Selector
Select between standalone and client mode on first launch.
"""

from __future__ import annotations

from typing import Optional
import logging
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.storage.jsonstore import JsonStore
from pathlib import Path

from .app import UltimateSystemApp

logger = logging.getLogger(__name__)


class ModeSelector(App):
    """
    Mode selector for choosing standalone or client mode.
    """
    
    def __init__(self):
        """Initialize mode selector"""
        super().__init__()
        self.store = JsonStore('ultimate_system_config.json')
    
    def build(self):
        """Build mode selection UI"""
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Title
        title = Label(
            text='Ultimate System',
            size_hint_y=None,
            height=60,
            font_size=28,
            bold=True
        )
        layout.add_widget(title)
        
        # Instructions
        instructions = Label(
            text='Select operation mode:',
            size_hint_y=None,
            height=40,
            font_size=18
        )
        layout.add_widget(instructions)
        
        # Standalone button
        standalone_btn = Button(
            text='Standalone Mode\n(Run locally with bundled backend)',
            size_hint_y=None,
            height=100
        )
        standalone_btn.bind(on_press=self.select_standalone)
        layout.add_widget(standalone_btn)
        
        # Client button
        client_btn = Button(
            text='Client Mode\n(Connect to API server)',
            size_hint_y=None,
            height=100
        )
        client_btn.bind(on_press=self.select_client)
        layout.add_widget(client_btn)
        
        # API URL input (for client mode)
        self.api_input = TextInput(
            hint_text='API URL (default: http://127.0.0.1:8000)',
            size_hint_y=None,
            height=50,
            multiline=False
        )
        layout.add_widget(self.api_input)
        
        return layout
    
    def select_standalone(self, instance):
        """Select standalone mode"""
        self.store.put('mode', value='standalone')
        self.store.put('api_url', value='')
        self.start_app('standalone')
    
    def select_client(self, instance):
        """Select client mode"""
        api_url = self.api_input.text.strip() or "http://127.0.0.1:8000"
        self.store.put('mode', value='client')
        self.store.put('api_url', value=api_url)
        self.start_app('client', api_url)
    
    def start_app(self, mode: str, api_url: Optional[str] = None):
        """Start main app with selected mode"""
        self.stop()
        app = UltimateSystemApp(mode=mode, api_url=api_url)
        app.run()
    
    def get_mode(self) -> Optional[str]:
        """Get saved mode"""
        try:
            if 'mode' in self.store:
                return self.store.get('mode')['value']
        except Exception:
            pass
        return None

