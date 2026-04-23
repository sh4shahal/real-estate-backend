from google import genai
import os
import time

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_response(message):
    prompt = f"""
    Answer the question in a clear and slightly detailed way.

    Rules:
    - Use bullet points
    - 5 to 7 points
    - Each point can be 1–2 short sentences
    - Keep it simple but informative
    - No markdown symbols like ** or headings

    Question: {message}
    """

    # 🔁 Retry logic
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text.strip()

        except Exception as e:
            if "503" in str(e):
                time.sleep(2)  # wait and retry
            else:
                return f"Error: {str(e)}"

    # 🔄 Fallback model
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )
        return response.text.strip()
    except Exception:
        return "Server is busy right now. Please try again in a few seconds."