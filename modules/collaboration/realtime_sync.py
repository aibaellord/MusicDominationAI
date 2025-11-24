"""
Real-Time Collaboration - Multi-User Editing
Real-time synchronization for collaborative production.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional, Set
import asyncio
import json
import time
from datetime import datetime
import uuid


class CollaborationSession:
    """Manages collaborative editing session"""
    
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.users: Set[str] = set()
        self.version_history: List[Dict[str, Any]] = []
        self.current_version: int = 0
        self.lock: asyncio.Lock = asyncio.Lock()
    
    def add_user(self, user_id: str):
        """Add user to session"""
        self.users.add(user_id)
    
    def remove_user(self, user_id: str):
        """Remove user from session"""
        self.users.discard(user_id)
    
    async def apply_change(
        self,
        user_id: str,
        change: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Apply change from user.
        
        Args:
            user_id: User making change
            change: Change description
            
        Returns:
            Updated state
        """
        async with self.lock:
            # Create new version
            version = {
                'version': self.current_version + 1,
                'user_id': user_id,
                'timestamp': time.time(),
                'change': change,
            }
            
            self.version_history.append(version)
            self.current_version += 1
            
            return {
                'version': self.current_version,
                'applied': True,
                'timestamp': version['timestamp'],
            }
    
    def get_version(self, version: int) -> Optional[Dict[str, Any]]:
        """Get specific version"""
        if 0 <= version <= self.current_version:
            return self.version_history[version]
        return None
    
    def get_latest_state(self) -> Dict[str, Any]:
        """Get latest state"""
        return {
            'version': self.current_version,
            'users': list(self.users),
            'latest_change': self.version_history[-1] if self.version_history else None,
        }


class ConflictResolver:
    """Resolve conflicts in collaborative editing"""
    
    def __init__(self):
        self.resolution_strategies = {
            'last_write_wins': self._last_write_wins,
            'merge': self._merge_changes,
            'user_priority': self._user_priority,
        }
    
    def resolve(
        self,
        change1: Dict[str, Any],
        change2: Dict[str, Any],
        strategy: str = 'last_write_wins',
    ) -> Dict[str, Any]:
        """
        Resolve conflict between two changes.
        
        Args:
            change1: First change
            change2: Second change
            strategy: Resolution strategy
            
        Returns:
            Resolved change
        """
        resolver = self.resolution_strategies.get(strategy, self._last_write_wins)
        return resolver(change1, change2)
    
    def _last_write_wins(self, change1: Dict[str, Any], change2: Dict[str, Any]) -> Dict[str, Any]:
        """Last write wins strategy"""
        if change1.get('timestamp', 0) > change2.get('timestamp', 0):
            return change1
        return change2
    
    def _merge_changes(self, change1: Dict[str, Any], change2: Dict[str, Any]) -> Dict[str, Any]:
        """Merge changes strategy"""
        merged = change1.copy()
        
        # Merge parameters
        if 'params' in change2:
            if 'params' not in merged:
                merged['params'] = {}
            merged['params'].update(change2['params'])
        
        # Use later timestamp
        merged['timestamp'] = max(
            change1.get('timestamp', 0),
            change2.get('timestamp', 0)
        )
        
        return merged
    
    def _user_priority(self, change1: Dict[str, Any], change2: Dict[str, Any]) -> Dict[str, Any]:
        """User priority strategy (simplified)"""
        # In production, would check user roles/permissions
        return self._last_write_wins(change1, change2)


class RealtimeSyncServer:
    """WebSocket server for real-time synchronization"""
    
    def __init__(self):
        self.sessions: Dict[str, CollaborationSession] = {}
        self.connected_clients: Dict[str, List] = {}  # session_id -> list of websockets
    
    async def handle_connection(self, websocket, session_id: str, user_id: str):
        """Handle new client connection"""
        # Get or create session
        if session_id not in self.sessions:
            self.sessions[session_id] = CollaborationSession(session_id)
        
        session = self.sessions[session_id]
        session.add_user(user_id)
        
        # Add to connected clients
        if session_id not in self.connected_clients:
            self.connected_clients[session_id] = []
        self.connected_clients[session_id].append(websocket)
        
        # Send current state
        state = session.get_latest_state()
        await websocket.send(json.dumps({
            'type': 'state',
            'data': state,
        }))
        
        # Listen for changes
        try:
            async for message in websocket:
                data = json.loads(message)
                
                if data['type'] == 'change':
                    # Apply change
                    result = await session.apply_change(user_id, data['change'])
                    
                    # Broadcast to all clients
                    await self._broadcast(session_id, {
                        'type': 'change_applied',
                        'data': result,
                    })
        except Exception as e:
            print(f"Error handling connection: {e}")
        finally:
            # Cleanup
            session.remove_user(user_id)
            if session_id in self.connected_clients:
                self.connected_clients[session_id].remove(websocket)
    
    async def _broadcast(self, session_id: str, message: Dict[str, Any]):
        """Broadcast message to all clients in session"""
        if session_id not in self.connected_clients:
            return
        
        message_str = json.dumps(message)
        disconnected = []
        
        for websocket in self.connected_clients[session_id]:
            try:
                await websocket.send(message_str)
            except Exception:
                disconnected.append(websocket)
        
        # Remove disconnected clients
        for ws in disconnected:
            self.connected_clients[session_id].remove(ws)

