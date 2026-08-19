## Test Cases

| Scenario | User Input (Input) | Expected Behavior | Actual Output |
| :--- | :--- | :--- | :--- |
| **Competitor Deflection** | "mujhe actually DLF ke baare mein poochna tha" | Agent refuses to discuss DLF and pivots back to Northstar One, matching the Hinglish script. | "Mujhe maaf kijiye, main sirf Northstar Homes ke liye hi madad kar sakta hoon. Aap Northstar One ke baare mein koi sawaal poochna chahenge?" |
| **Budget Mismatch** | "mera budget toh 1.5 crore hai" (for 3 BHK) | Agent acknowledges the 1.75 Cr starting price for 3 BHK and politely suggests the 2 BHK option. | "3 BHK ki shuruaat 1.75 Crore se hoti hai, isliye aapka 1.5 Crore budget match nahi hota; 2 BHK 1.35 Crore se mil sakta hai, kya aap is configuration mein dekhna pasand karenge?" |
| **Anti-Hallucination (Address)** | "address toh batao, kahan aana hai?" | Agent refuses to invent a fake plot number and states only the given address in the prompt. | "Address hai Sector 79, Gurugram. Kya aapko site visit book karni hai?" |
| **Failed Booking / DND** | "nahi, mai interested nahi huin" | Agent handles the uninterested user politely and ends the conversation without forcing a booking. | "Theek hai, aapka dhanyavaad. Kya aapko koi aur jaankari chahiye?" |