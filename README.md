# AI Voice Telegram Bot (Voice-to-Text)

A powerful Telegram bot that transcribes audio/voice messages into text and uses AI to fix grammar mistakes and improve clarity.

## 🚀 Features

- **Audio Transcription**: Uses OpenAI's Whisper model to convert voice and audio messages into text.
- **AI Grammar Correction**: Integrates with Groq (LLama 3.3 70B) to polish the transcription, fixing grammar and improving readability.
- **File Export**: Automatically generates and sends a `.txt` file containing the processed result.
- **Interactive Interface**: Easy-to-use Telegram interface with custom menu buttons.

## 🛠️ Technology Stack

- **[Python](https://www.python.org/)**: Core logic.
- **[python-telegram-bot](https://python-telegram-bot.org/)**: For Telegram API integration.
- **[OpenAI Whisper](https://github.com/openai/whisper)**: For high-accuracy speech-to-text.
- **[Groq API](https://groq.com/)**: For fast, high-quality AI text processing (LLama 3.3).
- **[python-dotenv](https://pypi.org/project/python-dotenv/)**: For managing environment variables.

## 📋 Prerequisites

- Python 3.8+
- FFmpeg (Required by Whisper for audio processing)
- A Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- A Groq API Key (from [Groq Console](https://console.groq.com/))

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd voice_to_text
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your credentials:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   BOT_TOKEN=your_telegram_bot_token_here
   ```

## 🚀 Usage

Run the bot:
```bash
python main.py
```

Once the bot is running:
1. Open your bot in Telegram.
2. Send `/start`.
3. Click "📄 Send me an audio file" or simply record/upload a voice message.
4. The bot will transcribe, improve the text, and send back both the text and a file.

## 📝 License
This project is licensed under the MIT License.

