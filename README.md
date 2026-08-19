# Northstar Homes AI Sales Agent

An AI-powered conversational sales agent built for "Northstar Homes," designed to handle real estate inquiries, qualify leads, handle objections, and book site visits for the Northstar One project in Sector 79, Gurugram.

## Tech Stack
* **Backend:** FastAPI (Python)
* **AI Provider:** Groq API
* **LLM:** `openai/gpt-oss-120b` (Chosen for optimal instruction adherence and JSON output)
* **Frontend:** HTML/CSS/JS (Vanilla)

## How to Run the Bot

1. **Clone the repository and navigate to the project directory:**
    ```bash
   git clone <your-repo-url>
   cd huvo-realestate-bot ```

2. **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate ```


3. **Install dependencies:**
```bash
pip install fastapi uvicorn python-dotenv pydantic groq

```

4. **Environment Setup:**
* Rename `.env.example` to `.env`.
* Add your active Groq API key: `GROQ_API_KEY=your_key_here`.


5. **Start the FastAPI server:**
```bash
uvicorn main:app --reload

```


6. **Access the chat interface at:** `http://127.0.0.1:8000/`

## Key Assumptions

* **Model Selection:** Assumed `openai/gpt-oss-120b` via Groq was necessary due to the high cognitive load of maintaining strict Hinglish Latin-script constraints alongside complex state transitions (booking, deflection).
* **Address Delivery:** Assumed standard industry practice where highly specific, unlisted plot/GPS details are shared directly by senior consultants via WhatsApp/SMS upon booking confirmation to prevent the LLM from hallucinating fake addresses.

## Known Limitations

* **Semantic Script Bleed:** Despite aggressive system prompt constraints forbidding Devanagari script for Hinglish inputs, the LLM occasionally reverts to Devanagari during high-cognitive-load state transitions (e.g., booking confirmations or handling complex objections).

## AI Tools Used

* **Groq Cloud API:** Utilized for ultra-low latency inference.

## Test Cases

| Scenario | User Input | Expected Behavior |
| --- | --- | --- |
| **Competitor Deflection** | "mujhe actually DLF ke baare mein poochna tha" | Agent refuses to discuss DLF and strictly pivots back to Northstar One. |
| **Budget Mismatch** | "mera budget toh 1.5 karoor hai" (for 3 BHK) | Agent acknowledges the 1.75 Cr starting price for 3 BHK and politely suggests the 2 BHK option. |
| **Anti-Hallucination** | "address toh batao, exact kahan aana hai?" | Agent refuses to invent a fake plot number and states senior consultants provide GPS details upon confirmation. |
| **Failed Booking / DND** | "nahi, aise hee time pass ke liye aaya tha" | Agent handles the uninterested user politely and ends the conversation without forcing a loop. |

```

```