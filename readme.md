# Math Bot Web Application

A simple web chat bot using FastAPI with a light theme interface for solving math problems.

## Workflow

```mermaid
graph TD
    A[User Input] --> B{Chat Endpoint}
    B --> C[Message Processing]
    C --> D[LLM Integration]
    D --> E{Response Format}
    E -->|Markdown| F[HTML Rendering]
    E -->|Mermaid| G[Diagram Generation]
    F --> H[Display Response]
    G --> H
    C --> I[History Management]
    I --> J[Context Preservation]
```

## Features

- **Interactive Chat Interface**: Users can ask math questions in natural language
- **LLM Integration**: Uses local LLM through Ollama for solving problems
- **Markdown Support**: Responses include formatted text and mathematical expressions
- **Mermaid Diagrams**: Supports diagram generation from code blocks
- **History Tracking**: Maintains conversation context

## Architecture

The application consists of two main components:

1. **Backend (math_bot.py)**: 
   - FastAPI web server
   - LLM communication layer
   - Message history management
   - Markdown to HTML conversion

2. **Frontend (mainpage.html)**:
   - Chat interface with user input
   - Real-time response display
   - Markdown rendering with Mermaid support
   - Responsive design

## Setup

1. Ensure Ollama is running locally
2. Install dependencies: `pip install fastapi uvicorn markdown requests`
3. Run the application: `uvicorn math_bot:app --reload`
4. Access at `http://localhost:8000`

## Usage

1. Enter a math question in the input field
2. Select grade level (for context)
3. Press Enter or click Send
4. View the response with formatted text and diagrams if applicable

## Model Configuration

The application uses the `mightykatun/qwen2.5-math:7b` model for all LLM interactions."# math_bot" 
