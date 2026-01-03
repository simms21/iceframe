"""
Utility functions for IceFrame Agent
"""
import json
from typing import Any, Dict

def format_tool_result(result: Any) -> str:
    """Format tool results for display"""
    if isinstance(result, dict):
        if 'error' in result:
            return f"❌ Error: {result['error']}"
        return json.dumps(result, indent=2)
    return str(result)

def format_response(response: Dict[str, Any]) -> str:
    """Extract and format the main content from LLM response"""
    return response.get("content", "No response")

def print_conversation_history(history: list, max_messages: int = 10):
    """Pretty print conversation history"""
    print("\n" + "="*80)
    print("CONVERSATION HISTORY")
    print("="*80)
    
    for i, msg in enumerate(history[-max_messages:]):
        role = msg.get("role", "unknown")
        content = msg.get("content", "")
        
        if role == "user":
            print(f"\n🧑 User:")
        elif role == "assistant":
            print(f"\n🤖 Assistant:")
        elif role == "tool":
            print(f"\n🔧 Tool Result:")
        elif role == "system":
            continue  # Skip system messages
        
        print(f"   {content[:200]}..." if len(content) > 200 else f"   {content}")
    
    print("\n" + "="*80)