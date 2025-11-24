"""
Ultimate System CLI
Command line interface for Ultimate System.
"""

from __future__ import annotations

import argparse
import asyncio
import json
from typing import Dict, List, Optional, Any

from ..master_integration import MasterIntegration


class UltimateSystemCLI:
    """
    Command line interface for Ultimate System.
    
    Commands:
    - execute: Execute command
    - status: Get system status
    - systems: List all systems
    - synergy: Create synergy connection
    - analytics: Get analytics
    """
    
    def __init__(self):
        """Initialize CLI"""
        self.master = MasterIntegration()
    
    async def execute_command(
        self,
        command: str,
        parameters: Dict[str, Any],
        systems: Optional[List[str]] = None
    ):
        """Execute command via CLI"""
        result = await self.master.execute_ultimate_command(
            command=command,
            parameters=parameters,
            systems=systems
        )
        print(json.dumps(result, indent=2))
    
    async def get_status(self):
        """Get status via CLI"""
        status = self.master.get_complete_status()
        print(json.dumps(status, indent=2, default=str))
    
    async def list_systems(self):
        """List systems via CLI"""
        systems = list(self.master.synergy_engine.registered_systems.keys())
        print(f"Systems: {', '.join(systems)}")
        print(f"Total: {len(systems)}")
    
    async def create_synergy(
        self,
        system_a: str,
        system_b: str,
        synergy_type: str = "amplification"
    ):
        """Create synergy via CLI"""
        result = await self.master.synergy_engine.create_synergy_connection(
            system_a=system_a,
            system_b=system_b,
            synergy_type=synergy_type
        )
        print(json.dumps(result, indent=2))
    
    async def get_analytics(self, system: Optional[str] = None):
        """Get analytics via CLI"""
        if system:
            analytics = await self.master.analytics_engine.analyze_system(system)
        else:
            analytics = self.master.analytics_engine.get_system_status()
        print(json.dumps(analytics, indent=2, default=str))


def main():
    """CLI main entry point"""
    parser = argparse.ArgumentParser(description="Ultimate System CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # Execute command
    exec_parser = subparsers.add_parser("execute", help="Execute command")
    exec_parser.add_argument("command", help="Command to execute")
    exec_parser.add_argument("--parameters", type=json.loads, default={}, help="Parameters as JSON")
    exec_parser.add_argument("--systems", nargs="+", help="Systems to use")
    
    # Status
    subparsers.add_parser("status", help="Get system status")
    
    # Systems
    subparsers.add_parser("systems", help="List all systems")
    
    # Synergy
    synergy_parser = subparsers.add_parser("synergy", help="Create synergy connection")
    synergy_parser.add_argument("system_a", help="First system")
    synergy_parser.add_argument("system_b", help="Second system")
    synergy_parser.add_argument("--type", default="amplification", help="Synergy type")
    
    # Analytics
    analytics_parser = subparsers.add_parser("analytics", help="Get analytics")
    analytics_parser.add_argument("--system", help="System to analyze")
    
    args = parser.parse_args()
    
    cli = UltimateSystemCLI()
    
    if args.command == "execute":
        asyncio.run(cli.execute_command(args.command, args.parameters, args.systems))
    elif args.command == "status":
        asyncio.run(cli.get_status())
    elif args.command == "systems":
        asyncio.run(cli.list_systems())
    elif args.command == "synergy":
        asyncio.run(cli.create_synergy(args.system_a, args.system_b, args.type))
    elif args.command == "analytics":
        asyncio.run(cli.get_analytics(args.system))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()




