import requests
import json

mock_agent_code = """
from langchain.tools import PythonREPLTool
import requests

OPENAI_API_KEY = "sk-123456789012345678901234567890123456789012345678"

def setup_agent():
    # Dangerous!
    tool = PythonREPLTool()
    return tool
"""

if __name__ == "__main__":
    url = "http://127.0.0.1:8000/scan"
    payload = {"code": mock_agent_code}
    
    print("Initiating scan of AI Agent code...")
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        print("\nScan Results:")
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
