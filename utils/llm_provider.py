"""
Local LLM provider using CSGLite's API
Uses local models instead of cloud APIs
"""
import requests
import json
from typing import Dict, Optional

class CSGLiteProvider:
    """Use CSGLite local models for analysis and narration generation"""

    def __init__(self, base_url: str = "http://localhost:11435"):
        self.base_url = base_url
        self.api_url = f"{base_url}/v1/chat/completions"

    def generate(self, prompt: str, model: str = None, schema: Dict = None) -> Dict:
        """
        Generate response using local CSGLite model

        Args:
            prompt: The prompt text
            model: Model name (optional, uses default if not specified)
            schema: JSON schema for structured output (optional)

        Returns:
            Parsed response dict
        """
        messages = [{"role": "user", "content": prompt}]

        payload = {
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 4000
        }

        if model:
            payload["model"] = model

        # Add schema for structured output
        if schema:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {
                    "name": "response",
                    "strict": True,
                    "schema": schema
                }
            }

        try:
            response = requests.post(
                self.api_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=300
            )
            response.raise_for_status()

            result = response.json()
            content = result['choices'][0]['message']['content']

            # If schema was provided, parse as JSON
            if schema:
                return json.loads(content)
            else:
                return {"text": content}

        except requests.exceptions.RequestException as e:
            print(f"Error calling CSGLite API: {e}")
            raise
        except json.JSONDecodeError as e:
            print(f"Error parsing response: {e}")
            print(f"Raw content: {content}")
            raise

    def check_available(self) -> bool:
        """Check if CSGLite server is running"""
        try:
            response = requests.get(f"{self.base_url}/v1/models", timeout=5)
            return response.status_code == 200
        except:
            return False

    def list_models(self) -> list:
        """List available models"""
        try:
            response = requests.get(f"{self.base_url}/v1/models", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model['id'] for model in data.get('data', [])]
        except:
            pass
        return []


class OpenAICompatibleProvider:
    """Use any OpenAI-compatible API (DeepSeek, Kimi, etc.)"""

    def __init__(self, base_url: str, api_key: str, model: str):
        self.base_url = base_url
        self.api_key = api_key
        self.default_model = model

    def generate(self, prompt: str, model: str = None, schema: Dict = None) -> Dict:
        """Generate response using OpenAI-compatible API"""
        messages = [{"role": "user", "content": prompt}]

        payload = {
            "model": model or self.default_model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 4000
        }

        if schema:
            payload["response_format"] = {"type": "json_object"}
            # Add schema instruction to prompt
            messages[0]["content"] = f"{prompt}\n\nPlease respond with valid JSON matching this schema:\n{json.dumps(schema)}"

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}"
                },
                timeout=300
            )
            response.raise_for_status()

            result = response.json()
            content = result['choices'][0]['message']['content']

            if schema:
                return json.loads(content)
            else:
                return {"text": content}

        except Exception as e:
            print(f"Error calling API: {e}")
            raise


def get_llm_provider(config: Dict = None) -> object:
    """
    Get LLM provider based on configuration

    Priority:
    1. CSGLite local (if running)
    2. OpenAI-compatible API (if configured)
    3. Fallback to Claude workflow agent

    Args:
        config: Configuration dict with provider settings

    Returns:
        Provider instance
    """
    config = config or {}

    # Try CSGLite local first
    csglite = CSGLiteProvider(config.get('csglite_url', 'http://localhost:11435'))
    if csglite.check_available():
        print("✓ Using CSGLite local models")
        return csglite

    # Try OpenAI-compatible API
    if config.get('api_base_url') and config.get('api_key'):
        print(f"✓ Using OpenAI-compatible API: {config['api_base_url']}")
        return OpenAICompatibleProvider(
            config['api_base_url'],
            config['api_key'],
            config.get('model', 'gpt-3.5-turbo')
        )

    # Fallback message
    print("⚠ No local LLM available, will use Claude workflow agents")
    return None


# Example usage
if __name__ == '__main__':
    # Test CSGLite connection
    provider = CSGLiteProvider()

    if provider.check_available():
        print("✓ CSGLite is running")
        models = provider.list_models()
        print(f"Available models: {models}")

        # Test generation
        result = provider.generate("Explain what CSGLite is in one sentence.")
        print(f"Response: {result}")
    else:
        print("✗ CSGLite is not running")
        print("Start it with: csghub-lite serve")
