import os
from google import genai
from dotenv import load_dotenv

# 1. Load the secret API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Initialize the new client
client = genai.Client(api_key=api_key)

def ask_ai_question(document_text, question, file_path=None):
    """
    Takes the extracted text (or the file itself if OCR is needed) 
    and asks Gemini the user's question.
    """
    try:
        # Check if our pdf_processor flagged this as an image-based PDF
        if document_text == "REQUIRES_OCR" and file_path:
            print("Notice: Image-based PDF detected. Uploading to Gemini for OCR...")
            
            # Upload the file directly using the new syntax
            uploaded_file = client.files.upload(file=file_path)
            
            prompt = f"Based ONLY on the provided document, answer this question: {question}"
            
            # Generate response using the new client and newer 2.5-flash model
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=[uploaded_file, prompt]
            )
            
            # Clean up by deleting the file from Google's servers
            client.files.delete(name=uploaded_file.name)
            
            return response.text
            
        else:
            # If it's a standard text PDF, just send the text

            prompt = f"""
            Based ONLY on the following document text, answer the user's question. 
            If the answer is not in the text, reply EXACTLY with: "Sorry, I don't know. The answer is not present in the provided document. Please ask a question relevant to its contents."
            
            Document Text:
            {document_text}
            
            Question: {question}
            """
            
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            return response.text
            
    except Exception as e:
        return f"An error occurred while contacting the AI: {e}"