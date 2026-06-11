#!/usr/bin/env python3
"""
Math Bot Web Application
A simple web chat bot using FastAPI with a light theme interface.
"""

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import markdown
from typing import List, Dict
import os
import datetime

# Import the LLM function from adamy_agent.py
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from adamy_agent import send_message_to_llm, preferred_model
except ImportError:
    # Fallback if adamy_agent.py is not available
    def send_message_to_llm(message, model=preferred_model):
        return "LLM integration not available. This is a simulated response."

app = FastAPI(title="Math Bot")

# In-memory storage for conversation history
conversation_history: List[Dict[str, str]] = []

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    # Read the HTML content from mainpage.html file
    html_file_path = os.path.join(os.path.dirname(__file__), "web", "mainpage.html")
    try:
        with open(html_file_path, "r", encoding="utf-8") as file:
            html_content = file.read()
        return html_content
    except FileNotFoundError:
        # Fallback to minimal HTML if file not found
        return "<html><body>Math Bot - Main Page</body></html>"

@app.post("/chat")
async def chat(message: str = Form(...), grade: str = Form(...)):
    """Handle chat messages and return responses"""
    
    # Add user message to history
    conversation_history.append({"role": "user", "content": message})
    
    # Determine which prompt to use based on grade selection
    if grade == "grade5":
        # Read the grade 5 prompt
        prompt_file = os.path.join(os.path.dirname(__file__), "grade5_prompt.txt")
    else:
        # Default to grade 3 prompt
        prompt_file = os.path.join(os.path.dirname(__file__), "grade3_prompt.txt")
    
    try:
        with open(prompt_file, "r", encoding="utf-8") as file:
            prompt_content = file.read()
    except FileNotFoundError:
        # Fallback if prompt file not found
        prompt_content = ""
    
    # Prepare the message to send to LLM with the appropriate prompt
    full_message = f"{prompt_content}\n\nUser: {message}"
    
    # Call the real LLM function with the full message
    response = send_message_to_llm(full_message, model=preferred_model)
    
    # If LLM call fails, fall back to the simulated response
    if response is None:
        response = generate_response(message)
    
    # Debug: output the full markdown response from the LLM with timestamp
    print(f"DEBUG: [{datetime.datetime.now().isoformat()}] full response markdown:\n{response}")
    
    # Add bot response to history
    conversation_history.append({"role": "assistant", "content": response})
    
    return {"response": response}

def generate_response(user_message: str) -> str:
    """Generate a response based on the user's message as fallback when LLM is not available"""
    # This is a fallback response generator when LLM is not accessible
    
    if "hello" in user_message.lower() or "hi" in user_message.lower():
        return "Hello there! I'm your math assistant. How can I help you with mathematics today?"
    
    elif "how to" in user_message.lower() or "explain" in user_message.lower():
        return f"I'd be happy to help explain that! For a detailed explanation of \"{user_message}\", I recommend checking out relevant math textbooks or online resources like Khan Academy or Wolfram MathWorld."
    
    elif "solve" in user_message.lower() or "calculate" in user_message.lower():
        return f"I can help you with that calculation. For complex mathematical problems, I suggest using tools like Wolfram Alpha or a scientific calculator. What specific calculation are you working on?"
    
    elif "formula" in user_message.lower():
        return "Mathematical formulas are essential for solving problems. Could you be more specific about which formula you need help with? For example: quadratic formula, Pythagorean theorem, etc."
    
    else:
        return f"I understand you're asking about \"{user_message}\". While I can provide general mathematical guidance, for specific calculations or detailed explanations, I recommend consulting specialized resources or a mathematics textbook. You can also try asking me to explain a specific concept in more detail."

if __name__ == "__main__":
    import uvicorn
    print("Starting Math Bot on http://0.0.0.0:20045")
    uvicorn.run(app, host="0.0.0.0", port=20045)