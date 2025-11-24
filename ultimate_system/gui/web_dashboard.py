"""
Web Dashboard
Embedded web dashboard for Ultimate System GUI.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
import threading

from ..api.endpoints import app as api_app
from ..master_integration import MasterIntegration

logger = logging.getLogger(__name__)


class WebDashboard:
    """
    Web Dashboard for Ultimate System.
    
    Provides web-based interface with:
    - System status visualization
    - Command execution interface
    - Synergy network visualization
    - Analytics dashboard
    """
    
    def __init__(self, port: int = 8080):
        """Initialize Web Dashboard"""
        self.port = port
        self.app = FastAPI(title="Ultimate System Dashboard")
        self.master = MasterIntegration()
        
        # Mount API endpoints
        self.app.mount("/api", api_app)
        
        # Add dashboard routes
        self._setup_routes()
        
        # Create static directory if needed
        self.static_dir = Path(__file__).parent / "static"
        self.static_dir.mkdir(exist_ok=True)
        
        # Mount static files
        if self.static_dir.exists():
            self.app.mount("/static", StaticFiles(directory=str(self.static_dir)), name="static")
        
        logger.info(f"Web Dashboard initialized on port {port}")
    
    def _setup_routes(self):
        """Setup dashboard routes"""
        
        @self.app.get("/", response_class=HTMLResponse)
        async def dashboard():
            """Main dashboard page"""
            return self._get_dashboard_html()
        
        @self.app.get("/status")
        async def get_status():
            """Get system status"""
            return self.master.get_complete_status()
    
    def _get_dashboard_html(self) -> str:
        """Generate dashboard HTML"""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ultimate System Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .header {
            background: rgba(255, 255, 255, 0.95);
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }
        
        .header h1 {
            color: #667eea;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 1.1em;
        }
        
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.95);
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }
        
        .card h2 {
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.5em;
        }
        
        .status-item {
            padding: 10px;
            margin: 5px 0;
            background: #f5f5f5;
            border-radius: 8px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .status-item .label {
            font-weight: 600;
            color: #333;
        }
        
        .status-item .value {
            color: #667eea;
            font-weight: 700;
        }
        
        .command-panel {
            background: rgba(255, 255, 255, 0.95);
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }
        
        .command-panel h2 {
            color: #667eea;
            margin-bottom: 20px;
        }
        
        .form-group {
            margin-bottom: 15px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 5px;
            font-weight: 600;
            color: #333;
        }
        
        .form-group input,
        .form-group select,
        .form-group textarea {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        
        .form-group input:focus,
        .form-group select:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn:active {
            transform: translateY(0);
        }
        
        .result {
            margin-top: 20px;
            padding: 15px;
            background: #f5f5f5;
            border-radius: 8px;
            max-height: 300px;
            overflow-y: auto;
        }
        
        .result pre {
            font-family: 'Courier New', monospace;
            font-size: 12px;
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 20px;
            color: #667eea;
        }
        
        .loading.active {
            display: block;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Ultimate System Dashboard</h1>
            <p>Complete control and monitoring of all systems</p>
        </div>
        
        <div class="grid">
            <div class="card">
                <h2>System Status</h2>
                <div id="system-status">
                    <div class="status-item">
                        <span class="label">Total Systems:</span>
                        <span class="value" id="total-systems">-</span>
                    </div>
                    <div class="status-item">
                        <span class="label">Total Use Cases:</span>
                        <span class="value" id="total-use-cases">-</span>
                    </div>
                    <div class="status-item">
                        <span class="label">Synergy Amplification:</span>
                        <span class="value" id="synergy-amp">-</span>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <h2>Core Systems</h2>
                <div id="core-systems">
                    <div class="status-item">
                        <span class="label">Loading...</span>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <h2>Advanced Systems</h2>
                <div id="advanced-systems">
                    <div class="status-item">
                        <span class="label">Loading...</span>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="command-panel">
            <h2>Execute Command</h2>
            <form id="command-form">
                <div class="form-group">
                    <label for="command">Command:</label>
                    <input type="text" id="command" name="command" placeholder="e.g., control_reality" required>
                </div>
                <div class="form-group">
                    <label for="parameters">Parameters (JSON):</label>
                    <textarea id="parameters" name="parameters" rows="4" placeholder='{"target": "market", "action": "engineer"}'></textarea>
                </div>
                <div class="form-group">
                    <label for="systems">Systems (comma-separated, leave empty for all):</label>
                    <input type="text" id="systems" name="systems" placeholder="temporal,reality,probability">
                </div>
                <button type="submit" class="btn">Execute Command</button>
            </form>
            <div class="loading" id="loading">Executing command...</div>
            <div class="result" id="result" style="display: none;">
                <h3>Result:</h3>
                <pre id="result-content"></pre>
            </div>
        </div>
    </div>
    
    <script>
        // Load system status
        async function loadStatus() {
            try {
                const response = await fetch('/status');
                const data = await response.json();
                
                document.getElementById('total-systems').textContent = data.total_systems || '-';
                document.getElementById('total-use-cases').textContent = data.total_use_cases || '-';
                document.getElementById('synergy-amp').textContent = 
                    (data.synergy_amplification || 0).toFixed(2) + 'x';
                
                // Update core systems
                const coreSystems = document.getElementById('core-systems');
                coreSystems.innerHTML = '';
                if (data.core_systems) {
                    Object.keys(data.core_systems).forEach(system => {
                        const item = document.createElement('div');
                        item.className = 'status-item';
                        item.innerHTML = `
                            <span class="label">${system}:</span>
                            <span class="value">Active</span>
                        `;
                        coreSystems.appendChild(item);
                    });
                }
                
                // Update advanced systems
                const advancedSystems = document.getElementById('advanced-systems');
                advancedSystems.innerHTML = '';
                if (data.advanced_systems) {
                    Object.keys(data.advanced_systems).forEach(system => {
                        const item = document.createElement('div');
                        item.className = 'status-item';
                        item.innerHTML = `
                            <span class="label">${system}:</span>
                            <span class="value">Active</span>
                        `;
                        advancedSystems.appendChild(item);
                    });
                }
            } catch (error) {
                console.error('Error loading status:', error);
            }
        }
        
        // Execute command
        document.getElementById('command-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const command = document.getElementById('command').value;
            const parametersText = document.getElementById('parameters').value;
            const systemsText = document.getElementById('systems').value;
            
            let parameters = {};
            if (parametersText.trim()) {
                try {
                    parameters = JSON.parse(parametersText);
                } catch (e) {
                    alert('Invalid JSON in parameters');
                    return;
                }
            }
            
            let systems = null;
            if (systemsText.trim()) {
                systems = systemsText.split(',').map(s => s.trim()).filter(s => s);
            }
            
            const loading = document.getElementById('loading');
            const result = document.getElementById('result');
            const resultContent = document.getElementById('result-content');
            
            loading.classList.add('active');
            result.style.display = 'none';
            
            try {
                const response = await fetch('/api/v1/execute', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        command: command,
                        parameters: parameters,
                        systems: systems
                    })
                });
                
                const data = await response.json();
                resultContent.textContent = JSON.stringify(data, null, 2);
                result.style.display = 'block';
            } catch (error) {
                resultContent.textContent = 'Error: ' + error.message;
                result.style.display = 'block';
            } finally {
                loading.classList.remove('active');
            }
        });
        
        // Load status on page load and refresh every 5 seconds
        loadStatus();
        setInterval(loadStatus, 5000);
    </script>
</body>
</html>
        """
    
    def start(self, host: str = "127.0.0.1", port: Optional[int] = None):
        """Start the web dashboard server"""
        if port is None:
            port = self.port
        
        config = uvicorn.Config(
            self.app,
            host=host,
            port=port,
            log_level="info"
        )
        server = uvicorn.Server(config)
        server.run()
    
    def start_background(self, host: str = "127.0.0.1", port: Optional[int] = None):
        """Start the web dashboard server in background thread"""
        if port is None:
            port = self.port
        
        def run_server():
            self.start(host, port)
        
        thread = threading.Thread(target=run_server, daemon=True)
        thread.start()
        logger.info(f"Web Dashboard started in background on {host}:{port}")
        return thread

