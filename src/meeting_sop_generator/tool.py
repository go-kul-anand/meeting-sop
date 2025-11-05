from crewai_tools import tool
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini 2.5 Flash model
model = genai.GenerativeModel("gemini-2.5-flash")

@tool("meeting-sop-generator", description="Generate a clear SOP from a meeting recording using Gemini 2.5 Flash")
def generate_meeting_sop(file_path: str) -> str:
    """
    Takes a meeting audio file, transcribes it, and creates an SOP.
    Args:
        file_path (str): Path to the meeting recording file (.mp3, .wav)
    Returns:
        str: Generated SOP text
    """

    # 1️⃣ Upload & Transcribe
    print(f"Uploading and transcribing audio file: {file_path}")
    audio_file = genai.upload_file(file_path)
    transcript_response = model.generate_content(
        [audio_file, "Transcribe this meeting and summarize key points."]
    )
    transcript = transcript_response.text.strip()

    # 2️⃣ Generate SOP
    sop_prompt = f"""
    You are a documentation expert.
    Based on this transcript, create a professional Standard Operating Procedure (SOP)
    including:
    - Purpose
    - Step-by-step process
    - Responsible roles
    - Tools used
    - Expected outcome

    Transcript:
    {transcript}
    """

    sop_response = model.generate_content(sop_prompt)
    sop_text = sop_response.text.strip()

    return sop_text
