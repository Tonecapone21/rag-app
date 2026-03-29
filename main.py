import os
from dotenv import load_dotenv
from pathlib import Path
import anthropic
import fitz  # pymupdf

dotenv_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

pdf_text = extract_text_from_pdf("AH_Resume_10.29.pdf")

print("Resume loaded. Ask me anything about it.")
print("Type 'quit' to exit.")
print("-----------------------------------")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=f"""You are a helpful assistant that answers questions 
        about the following resume. Only use information from the resume 
        to answer questions. Here is the resume content:
        
        {pdf_text}""",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    
    print(f"Claude: {response.content[0].text}")
    print()