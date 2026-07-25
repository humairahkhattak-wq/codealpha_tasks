import os
from dotenv import load_dotenv
from google import genai

def get_api_key():
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    load_dotenv(dotenv_path=env_path, override=True)
    return os.getenv("GEMINI_API_KEY")

def generate_answer(query: str) -> str:
    """
    Sends the user's query to Google Gemini via the new google.genai SDK
    and returns the generated response.
    """
    api_key = get_api_key()
    
    if not api_key or api_key == "your_gemini_api_key_here":
        return (
            "**API Key Required!**\n\n"
            "Please ensure the Gemini API key is properly set in the `.env` file."
        )

    try:
        client = genai.Client(api_key=api_key)
        
        system_prompt = (
            "You are a helpful, intelligent, and concise AI assistant. "
            "The user asked a question that was not found in the official CloudSync FAQ database, "
            "so you are stepping in to answer it using your general knowledge. "
            "Answer directly, accurately, and format your response cleanly using Markdown."
        )

        models_to_try = [
            'gemini-3.5-flash-lite',
            'gemini-3.5-flash',
            'gemini-3.6-flash',
        ]
        
        last_error = None
        for model_name in models_to_try:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=f"{system_prompt}\n\nUser Question: {query}\nAnswer:"
                )
                return response.text
            except Exception as e:
                last_error = e
                error_str = str(e)
                if "429" in error_str or "quota" in error_str.lower() or "404" in error_str:
                    continue
                else:
                    return f"An error occurred: {error_str}"
        
        return f"An error occurred while connecting to the AI: {str(last_error)}"
        
    except Exception as e:
        return f"An error occurred while connecting to the AI: {str(e)}"
