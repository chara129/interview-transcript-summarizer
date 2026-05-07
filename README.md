# === OVERWRITE README.md with Proper Content ===

readme_content = """# Interview Transcript Summarizer

## Overview
A Python script that takes an interview transcript as input and produces a **structured summary** using Groq LLM.  
It extracts key topics, candidate profile, strengths, concerns, and hiring recommendation.

Designed for the AI Systems Intern assignment.

---

## Features
- Clean structured JSON output
- Works on both technical (Angular/Ionic) and managerial transcripts
- Includes strengths, concerns, overall score & recommendation
- Auto-saves summary as JSON file
- Easy to run from command line

---

## How to Run

### 1. Install Dependencies
```bash
pip install groq python-dotenv

2. Setup API Key
GROQ_API_KEY=gsk_your_actual_key_here
3. Run the Script
python summarizer.py sample_transcript_assignment_1.txt

Model Used

Provider: Groq
Model: llama-3.3-70b-versatile


Prompt Iterations
Detailed evolution of prompts is documented in prompt_iterations.md
