from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import random
import os

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🏏 IPL AI Bot Active!")

async def toss(update: Update, context: ContextTypes.DEFAULT_TYPE):

    teams = [
        ("CSK", "RCB"),
        ("MI", "KKR"),
        ("GT", "RR")
    ]

    match = random.choice(teams)

    percent = random.randint(52, 67)

    text = f"""
🏏 Match:
{match[0]} vs {match[1]}

🤖 AI Toss Prediction:

{match[0]} — {percent}%
{match[1]} — {100-percent}%

🎯 Predicted Winner:
{match[0]}
"""

    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("toss", toss))

app.run_polling()