# llm_provider.py
import requests
import json
from typing import List, Dict, Optional

class OllamaProvider:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2"):
        """
        Initialize Ollama provider
        
        Args:
            base_url: Ollama server URL
            model: Model name (e.g., 'llama3.2', 'codellama', 'mistral')
        """
        self.base_url = base_url
        self.model = model
        self.generate_url = f"{base_url}/api/generate"
        self.chat_url = f"{base_url}/api/chat"
    
    def is_available(self) -> bool:
        """Check if Ollama server is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            print(f"Ollama not available: {e}")
            return False
    
    def get_available_models(self) -> List[str]:
        """Get list of available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model['name'] for model in data.get('models', [])]
            return []
        except Exception as e:
            print(f"Error getting models: {e}")
            return []
    
    def generate_response(self, 
                         messages: List[Dict[str, str]], 
                         system_prompt: Optional[str] = None,
                         temperature: float = 0.7,
                         max_tokens: int = 1000) -> str:
        """
        Generate response using Ollama chat API
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            system_prompt: Optional system prompt to set behavior
            temperature: Randomness (0.0 to 1.0)
            max_tokens: Maximum response length
            
        Returns:
            Generated response text
        """
        try:
            # Prepare messages for Ollama
            ollama_messages = []
            
            # Add system message if provided
            if system_prompt:
                ollama_messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            # Add conversation messages
            ollama_messages.extend(messages)
            
            # Make request to Ollama
            payload = {
                "model": self.model,
                "messages": ollama_messages,
                "stream": False,  # We want complete response, not streaming
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens,
                }
            }
            
            response = requests.post(
                self.chat_url,
                json=payload,
                timeout=60  # Longer timeout for AI generation
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("message", {}).get("content", "No response generated")
            else:
                error_msg = f"Ollama API error: {response.status_code}"
                if response.text:
                    error_msg += f" - {response.text}"
                return f"Error: {error_msg}"
                
        except requests.exceptions.ConnectionError:
            return "Error: Cannot connect to Ollama. Make sure Ollama is running (ollama serve)"
        except requests.exceptions.Timeout:
            return "Error: Request timed out. The model might be taking too long to respond."
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def generate_simple(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Simple generation for single prompts
        
        Args:
            prompt: The prompt to send
            system_prompt: Optional system prompt
            
        Returns:
            Generated response
        """
        messages = [{"role": "user", "content": prompt}]
        return self.generate_response(messages, system_prompt)

# Test the provider (optional)
if __name__ == "__main__":
    provider = OllamaProvider()
    
    # Test availability
    if provider.is_available():
        print("✅ Ollama is available")
        
        # Test available models
        models = provider.get_available_models()
        print(f"Available models: {models}")
        
        # Test simple generation
        response = provider.generate_simple(
            "Hello! Can you help me with Python programming?",
            "You are a helpful coding tutor."
        )
        print(f"Test response: {response}")
    else:
        print("❌ Ollama is not available. Make sure to run 'ollama serve'")

