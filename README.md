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
   git clone https://github.com/Rohan-malhotra555/Huvo-AI-assessment
   cd huvo-realestate-bot

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate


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

| Scenario | User Input (Input) | Expected Behavior | Actual Output |
| :--- | :--- | :--- | :--- |
| **Competitor Deflection** | "mujhe actually DLF ke baare mein poochna tha" | Agent refuses to discuss DLF and pivots back to Northstar One, matching the Hinglish script. | "Mujhe maaf kijiye, main sirf Northstar Homes ke liye hi madad kar sakta hoon. Aap Northstar One ke baare mein koi sawaal poochna chahenge?" |
| **Budget Mismatch** | "mera budget toh 1.5 crore hai" (for 3 BHK) | Agent acknowledges the 1.75 Cr starting price for 3 BHK and politely suggests the 2 BHK option. | "3 BHK ki shuruaat 1.75 Crore se hoti hai, isliye aapka 1.5 Crore budget match nahi hota; 2 BHK 1.35 Crore se mil sakta hai, kya aap is configuration mein dekhna pasand karenge?" |
| **Anti-Hallucination (Address)** | "address toh batao, kahan aana hai?" | Agent refuses to invent a fake plot number and states only the given address in the prompt. | "Address hai Sector 79, Gurugram. Kya aapko site visit book karni hai?" |
| **Failed Booking / DND** | "nahi, mai interested nahi huin" | Agent handles the uninterested user politely and ends the conversation without forcing a booking. | "Theek hai, aapka dhanyavaad. Kya aapko koi aur jaankari chahiye?" |

```

```