#!/usr/bin/env python3
"""
Simple Python demo script for Adamy Agent
This script demonstrates basic functionality including communication with local LLM through Ollama.
"""

import requests
import json

#preferred_model = 'mightykatun/qwen2.5-math:7b'
#preferred_model = 'qwen3-coder:30b'
preferred_model = 'qwen3.6:35b'


def send_message_to_llm(message, model=preferred_model):
    """
    Send a message to a local LLM engine through Ollama
    
    Args:
        message (str): The message to send to the LLM
        model (str): The name of the model to use (default: qwen3.6)
    
    Returns:
        str: Response from the LLM or None if error occurred
    """
    try:
        # Ollama API endpoint for generating responses
        url = "http://localhost:11434/api/generate"
        
        # Prepare the payload
        payload = {
            "model": model,
            "prompt": message,
            "stream": False
        }
        
        # Send request to Ollama
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        
        # Parse the response
        result = response.json()
        return result.get("response", "No response received")
        
    except requests.exceptions.RequestException as e:
        print(f"Error communicating with Ollama: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def main():
    """Main function to run the demo"""
    print("Starting Adamy Agent Demo with Ollama Integration")
    print("=" * 60)
    
    # Example message to send to LLM
    user_message = "Hello, can you explain what a local LLM is?"
    
    print(f"Sending message to LLM: {user_message}")
    print("-" * 60)
    
    # Send message to LLM and get response
    llm_response = send_message_to_llm(user_message, model=preferred_model)
    
    if llm_response:
        print("LLM Response:")
        print(llm_response)
        print("-" * 60)
        print("Demo completed successfully!")
    else:
        print("Failed to get response from LLM")

if __name__ == "__main__":
    main()