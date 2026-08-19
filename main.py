from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from groq import Groq
from prompt import SYSTEM_PROMPT, ANALYTICS_SYSTEM_PROMPT
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# 1. Load secret variables from the .env file
load_dotenv()

# 2. Initialize the FastAPI application
app = FastAPI()

# 3. Tell FastAPI where to find our HTML file
app.mount("/static", StaticFiles(directory="static"), name="static")

# 4. Connect to Groq using our API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 5. Define exactly what data we expect from the user
class ChatRequest(BaseModel):
    session_id: str
    message: str

class EndChatRequest(BaseModel):
    session_id: str

# 6. Create a simple dictionary to remember conversations
conversation_memory = {}

# 7. Route to serve the webpage
@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")

# 8. The main chat route
@app.post("/chat")
def chat_with_agent(request: ChatRequest):
    session_id = request.session_id
    user_message = request.message

    # If this is a new user, start their memory with the System Prompt
    if session_id not in conversation_memory:
        conversation_memory[session_id] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    # Add the user's new message to their memory history
    conversation_memory[session_id].append({"role": "user", "content": user_message})

    # Send the entire memory history to the Llama 3 model on Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=conversation_memory[session_id]
    )

    # Extract the AI's reply from the response
    ai_reply = response.choices[0].message.content

    # Save the AI's reply back into the memory so it remembers what it just said
    conversation_memory[session_id].append({"role": "assistant", "content": ai_reply})

    # Send the text back to the frontend
    return {"reply": ai_reply}

# 9. Route to generate analytics when the chat ends
@app.post("/end-chat")
def end_conversation(request: EndChatRequest):
    session_id = request.session_id
    
    if session_id not in conversation_memory:
         return {"error": "Session not found"}

    # Add the hidden analytics prompt to the end of the conversation history
    analysis_history = conversation_memory[session_id] + [
        {"role": "system", "content": ANALYTICS_SYSTEM_PROMPT}
    ]

    # Ask the AI to read the history and output pure JSON analytics
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=analysis_history,
        response_format={"type": "json_object"}
    )

    analytics_data = response.choices[0].message.content
    return {"analytics": analytics_data}