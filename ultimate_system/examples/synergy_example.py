"""
Synergy Example
Example of using synergy connections.
"""

import asyncio
from ultimate_system.master_integration import MasterIntegration


async def main():
    """Synergy example"""
    master = MasterIntegration()
    
    # Create synergy connection
    print("Creating synergy connection...")
    result = await master.synergy_engine.create_synergy_connection(
        system_a="temporal",
        system_b="reality",
        synergy_type="ultimate",
        strength=1.0
    )
    
    print(f"Synergy created: {result}")
    print(f"Amplification factor: {result['amplification_factor']}")
    
    # Execute with synergy
    print("\nExecuting with synergy...")
    synergy_result = await master.synergy_engine.execute_synergistic_operation(
        operation_id="synergy_test",
        systems=["temporal", "reality"],
        operation_type="amplify",
        parameters={"value": 10.0}
    )
    
    print(f"Synergy result: {synergy_result}")
    print(f"Total amplification: {synergy_result['total_amplification']}")


if __name__ == "__main__":
    asyncio.run(main())




