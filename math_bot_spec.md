#this is dev spec for building math_bot web app

##task list

1. create a simple web chat bot, using GIT light theme for css. Using fastapi. Port=20045, bind to 0.0.0.0
2. the top section is conversation box which hold the chat messages from user and LLM engine
3. The bottom section is a input text box, and a "send" button
4. after user type some text, hit "enter" key or click send button, the user message is sent to LLM
5. LLM return response as mark down format text to conversation box. use "markitdown" libary