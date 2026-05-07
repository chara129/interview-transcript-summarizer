import sys
import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def summarize_transcript(transcript_text):
    prompt = f"""You are an expert recruiter. Analyze this interview transcript.

TRANSCRIPT:
{transcript_text}

Return **ONLY** valid JSON (no extra text):

{{
  "topics_covered": ["topic1", "topic2", "..."],
  "profile": "Role + Level",
  "candidate_summary": "4-6 sentence summary",
  "strengths": ["strength 1", "strength 2"],
  "concerns": ["concern 1"],
  "overall_score": 8,
  "recommendation": "Strong Hire / Hire / Consider / Not Recommended"
}}
"""
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=1200,
        response_format={"type": "json_object"}
    )
    
    result = response.choices[0].message.content
    result = re.sub(r"^```json\n|\n```$", "", result.strip())
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <file.txt>")
        sys.exit(1)
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        text = f.read()
    print(summarize_transcript(text))
