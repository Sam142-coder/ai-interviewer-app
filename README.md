# IntervAI

Interview Smarter. Perform Better.

A Streamlit-based mock interview application that analyzes PDF resumes with PyPDF and Groq, conducts a text interview, evaluates answers, and displays a score out of 100.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set a Groq API key and an available Groq model ID:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_available_groq_model_id
```

## Run the app

```powershell
streamlit run app.py
```

## Run tests

```powershell
pytest -q
```

## Optional API

```powershell
uvicorn api:app --reload
```

Open `http://127.0.0.1:8000/docs` for local API documentation.

## Beyond Presence video mode

The app creates a Beyond Presence Managed Agent when Video Interview is selected. It embeds that agent through an official iframe and asks the same five Groq-generated questions used by the text flow.

After the video call, the app retrieves candidate user messages from the conversation transcript and sends them to Groq for the same 0–10 answer evaluation and 0–100 final score.

When using the video mode:

- Use HTTPS and allow camera and microphone access for the app and Beyond Presence.
- If the embedded call cannot access media devices, use the "Open video interview in a full browser tab" button.
- In Chrome or Edge, select the camera/microphone icon beside the address bar and set both permissions to Allow.
- The interview answers must be spoken into the microphone. Typed chat messages are not used as video interview answers.

Set the following optional environment variables:

```env
BEYOND_PRESENCE_API_KEY=your_key
BEYOND_PRESENCE_AVATAR_ID=1c8f60a9-007f-48df-bc71-6adb7b8c629c
```

A Beyond Presence agent is created for each interview. The key remains server-side and is never returned to the browser.

## Privacy

Do not commit `.env`, private resumes, transcripts, recordings, or API keys. The text-based PDF feature does not OCR scanned PDFs.
