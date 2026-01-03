from typing import Any, Dict, List, Optional
import requests
import os
from iceframe.agent.llm_base import BaseLLM, LLMConfig

class LocalLLM(BaseLLM):
    """Local LLM provider using Ollama API"""

    def __init__(self, config: LLMConfig):
        super().__init__(config)
        self.base_url = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip('/')
        self.model = config['model'] or "llama2"

    def chat(self, messages: List[Dict[str, str]], tools: Optional[List[Dict]] = None) -> Dict[str, Any]:
        """Send chat messages to Ollama API"""
        
        # Prepare the request - Ollama uses different parameter names
        data = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": self.config.get('temperature', 0.7),
                "num_predict": self.config.get('max_tokens', 2048)  # Ollama uses num_predict
            }
        }

        # Add tools if provided
        if tools:
            data["tools"] = tools

        print(f"Request URL: {self.base_url}/api/chat")
        print(f"Request data: {data}")
        
        try:
            response = requests.post(
                f"{self.base_url}/api/chat", 
                json=data,
                timeout=120  # Add timeout for long-running requests
            )
            
            print(f"Response status: {response.status_code}")
            print(f"Response body: {response.text}")
            
            if response.status_code != 200:
                raise Exception(f"Ollama API error (status {response.status_code}): {response.text}")

            result = response.json()

            # Ollama response structure:
            # {
            #   "model": "llama3.2",
            #   "created_at": "2024-01-01T00:00:00.000Z",
            #   "message": {
            #     "role": "assistant",
            #     "content": "Hello! How can I help you?",
            #     "tool_calls": [...]  # if tools were used
            #   },
            #   "done": true
            # }

            message = result.get("message", {})
            content = message.get("content", "")
            tool_calls = []
            
            # Parse tool calls if present
            if message.get("tool_calls"):
                for tc in message["tool_calls"]:
                    tool_calls.append({
                        "id": tc.get("id", ""),
                        "type": "function",
                        "function": {
                            "name": tc.get("function", {}).get("name", ""),
                            "arguments": tc.get("function", {}).get("arguments", "{}")
                        }
                    })

            return {
                "content": content,
                "tool_calls": tool_calls,
                "role": message.get("role", "assistant")
            }
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Request failed: {str(e)}")
        except Exception as e:
            raise Exception(f"Ollama API error: {str(e)}")

    def stream_chat(self, messages: List[Dict[str, str]]):
        """Stream chat responses from Ollama API"""
        raise NotImplementedError("Streaming is not supported by the local LLM")