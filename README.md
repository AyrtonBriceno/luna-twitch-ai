# Luna Twitch AI

An interactive AI VTuber and Twitch streamer bot powered by **Google Gemini**, **TwitchIO**, and **Edge TTS**. Luna listens to live Twitch chat in real time, responds in character with short-term conversational memory, speaks aloud via neural text-to-speech, and exports live subtitles for OBS Studio.

---

## Architecture

The project follows a clean separation between domain state and external infrastructure:

```text
luna-twitch-ai/
├── main.py                         # Application entry point
├── config.py                       # Environment-based configuration & Gemini initialization
├── .env.example                    # Template for required environment variables
├── domain/
│   └── memory.py                   # Persona system prompt & sliding-window chat history
├── infrastructure/
│   ├── twitch_client.py            # TwitchIO bot, concurrency guard, & OBS subtitle output
│   ├── ai_client.py                # Google Gemini inference client
│   └── voice_client.py             # Edge TTS synthesis & Pygame audio playback
└── backup/
    └── streamer.py                 # Legacy CLI prototype using local Ollama
```

### Runtime Pipeline

1. **Chat Ingestion (`infrastructure/twitch_client.py`)**: `LunaTwitchBot` connects to the configured Twitch channel and listens for incoming messages. A busy-state flag (`luna_ocupada`) acts as a semaphore so Luna processes one interaction at a time without overlapping audio.
2. **Context & Memory (`domain/memory.py`)**: `LunaMemory` maintains Luna's VTuber system instruction and a rolling window of the latest 10 messages (`limite_mensajes=10`).
3. **LLM Inference (`infrastructure/ai_client.py`)**: `AIClient` sends the conversation history to the Gemini API (`gemini-3-flash-preview`) and returns Luna's response with graceful fallback handling.
4. **Live Subtitles & Speech (`infrastructure/voice_client.py`)**: The response is written to `subtitulos.txt` (for OBS Studio text sources), synthesized with `edge-tts` (`es-MX-DaliaNeural`), played via `pygame.mixer`, and cleared once speech finishes.

---

## Tech Stack

- **Language**: Python 3.10+
- **Twitch Integration**: [`twitchio`](https://github.com/TwitchIO/TwitchIO)
- **LLM Inference**: [`google-generativeai`](https://github.com/google-gemini/deprecated-generative-ai-python) (Gemini API) — *earlier versions (`v0.1`–`v1.1`) used local [`ollama`](https://ollama.com/)*
- **Text-to-Speech**: [`edge-tts`](https://github.com/rany2/edge-tts)
- **Audio Playback**: [`pygame`](https://www.pygame.org/)
- **Configuration**: [`python-dotenv`](https://github.com/theskumar/python-dotenv)

---

## Version History

| Tag | Milestone |
| :--- | :--- |
| `v0.1-pre-alpha` | Initial pre-alpha prototype with local Ollama and TwitchIO |
| `v1.0-alpha` | Alpha 1.0 core Twitch bot and refined persona/temperature |
| `v1.1` | Local LLM integration refinements with Ollama and live subtitle support |
| `v1.2` | Migration of the inference pipeline from Ollama to the Google Gemini API |
| `v1.3` | Movement system & live interaction update milestone |

---

## Setup & Configuration

### 1. Clone the repository and create a virtual environment

```bash
git clone <your-repo-url>
cd luna-twitch-ai
python -m venv venv
```

Activate the virtual environment:

- **Windows (PowerShell)**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **macOS / Linux**:
  ```bash
  source venv/bin/activate
  ```

### 2. Install dependencies

```bash
pip install twitchio google-generativeai edge-tts pygame python-dotenv
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

```env
# Twitch Bot Credentials (generate at https://twitchapps.com/tmi/)
TWITCH_TOKEN=oauth:your_twitch_oauth_token_here
TWITCH_CHANNEL=your_twitch_channel_here

# Google Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here
LLM_TEMPERATURE=0.8
```

> **Security note**: Never commit your `.env` file. It is already excluded via `.gitignore`.

---

## Running the Project

Start the Twitch bot with:

```bash
python main.py
```

### OBS Studio Subtitles (Optional)

When Luna speaks, the bot automatically writes her current line to `subtitulos.txt` in the project root and clears it when playback finishes. In OBS Studio, add a **Text (GDI+)** or **Text (FreeType 2)** source, enable **Read from file**, and point it to `subtitulos.txt`.
