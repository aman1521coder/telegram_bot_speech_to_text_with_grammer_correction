from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import CommandHandler, MessageHandler, ContextTypes, Application, filters
import os
from openai import OpenAI
from dotenv import load_dotenv
import whisper
import tempfile
import asyncio
import io

# Load environment variables
load_dotenv()

OPEN_AI_API_KEY = os.getenv("GROQ_API_KEY")
bot_token = os.getenv("BOT_TOKEN")

# Model configurations
MODEL_NAME = "llama-3.3-70b-versatile"
TEMPERATURE = 0.7
model = whisper.load_model("base")

client = OpenAI(api_key=OPEN_AI_API_KEY, base_url="https://api.groq.com/openai/v1")

def process_audio_pipeline(file_path: str) -> str:
    try:
     
        result = model.transcribe(file_path)
        text = result["text"]

        # Step 2: Grammar correction
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": "Fix grammar mistakes and improve clarity only."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0.3,
            max_tokens=500,
        )

        corrected = response.choices[0].message.content.strip()
        return corrected

    except Exception as e:
        print(f"Pipeline error: {e}")
        return "Processing failed. Please try again."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    await update.message.reply_text('Hello! I am your AI assistant. You can send me an audio file to get a summary of its contents.')
    
    keyboard = [[KeyboardButton(text="📄 Send me an audio file")]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)

    await update.message.reply_text("📄 Send me an audio file", reply_markup=reply_markup)

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.user_data.get("processing"):
        await update.message.reply_text("Please wait, I'm still processing your previous request.")
        return 
    if update.message.text == "📄 Send me an audio file":
        context.user_data["awaiting_audio"] = True
        await update.message.reply_text("Please send me an audio file.")

async def handle_audio(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.user_data.get("awaiting_audio"):
      
        return

    if context.user_data.get("processing"):
        await update.message.reply_text("⏳ Still processing previous request...")
        return
       
    context.user_data["awaiting_audio"] = False
    context.user_data["processing"] = True
    

    temp_file_path = None
    txt_path = None

    try:
        file = update.message.audio or update.message.voice
        
        tg_file = await file.get_file() 
        
   
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:
    
            await tg_file.download_to_drive(temp_file.name)
            temp_file_path = temp_file.name
        
        await update.message.reply_text("Audio received. Processing...")

   
        corrected_text = await asyncio.to_thread(
            process_audio_pipeline,
            temp_file_path,
        )
        
        await update.message.reply_text(corrected_text)

        with tempfile.NamedTemporaryFile(mode="w+", suffix=".txt", delete=False, encoding='utf-8') as txt_file:
            txt_file.write(corrected_text)
            txt_path = txt_file.name
    
      
        with open(txt_path, 'rb') as f:
            await update.message.reply_document(document=f, filename="summary.txt")

    except Exception as e:
        print(f"Error processing audio: {e}")
        await update.message.reply_text("Sorry, there was an error processing your audio file.")
    
    finally:
        # Cleanup
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)
        if txt_path and os.path.exists(txt_path):
            os.remove(txt_path)
            
        await update.message.reply_text("Successfully processed your audio file.")
        context.user_data["processing"] = False

def main():
    print("Bot is starting...")
    app = Application.builder().token(bot_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(MessageHandler(filters.AUDIO | filters.VOICE, handle_audio))
    app.run_polling()

if __name__ == "__main__":
    main()