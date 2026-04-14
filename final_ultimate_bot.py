
import asyncio
import random
import time
import uuid
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

MAIN_ADMIN = 5300034004
ADMIN2_USERS = set()

MAX_DURATION = 300
COOLDOWN = 120
UPDATE_MODE = False
MAX_CONCURRENT = 8

KEYS = {}
USERS = {}
LAST_USED = {}
ACTIVE_TASKS = 0

def is_admin(uid):
    return uid == MAIN_ADMIN or uid in ADMIN2_USERS

# ✅ START MESSAGE
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id

    if is_admin(uid):
        msg = (
            "👑 Welcome to our PRIVATE SERVER 🎯💨\n\n"
            "⚡ Commands:\n"
            "/help - Show help\n"
            "/status - Bot status\n"
            "/run <IP> <PORT> <TIME>\n\n"
            "🚀 Enjoy Full Access!"
        )
    else:
        msg = "❌ Unauthorised Login\nContact admin"

    await update.message.reply_text(msg)

# ✅ HELP
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📖 HELP MENU\n\n"
        "/run <IP> <PORT> <TIME>\n"
        "Example:\n"
        "/run 1.1.1.1 80 60\n\n"
        "⚡ Max Time: 300s\n"
        "⚡ Cooldown: 120s"
    )
    await update.message.reply_text(msg)

# ✅ STATUS
async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        f"🤖 BOT STATUS\n\n"
        f"Active Tasks: {ACTIVE_TASKS}/{MAX_CONCURRENT}\n"
        f"Update Mode: {'ON' if UPDATE_MODE else 'OFF'}"
    )
    await update.message.reply_text(msg)

# ✅ RUN COMMAND WITH UI
async def run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global ACTIVE_TASKS

    uid = update.effective_user.id

    if not is_admin(uid):
        return await update.message.reply_text("❌ No Access")

    if ACTIVE_TASKS >= MAX_CONCURRENT:
        return await update.message.reply_text("🚫 Server Busy (Max 8 Running)")

    try:
        target = context.args[0]
        port = context.args[1]
        duration = int(context.args[2])
    except:
        return await update.message.reply_text("Usage: /run <IP> <PORT> <TIME>")

    if duration > MAX_DURATION:
        return await update.message.reply_text("❌ Max 300 seconds allowed")

    ACTIVE_TASKS += 1

    msg = await update.message.reply_text("🚀 Starting Attack...\n")

    for i in range(duration):
        await asyncio.sleep(1)
        p = int((i + 1) / duration * 100)
        bar = "█" * (p // 10) + "░" * (10 - p // 10)

        text = (
            f"🎯 TARGET: {target}:{port}\n"
            f"⚡ METHOD: PRIVATE SERVER 🎯💨\n"
            f"📊 PROGRESS:\n[{bar}] {p}%\n"
            f"⏳ TIME LEFT: {duration - (i+1)}s\n"
            f"🔥 CONCURRENT: {ACTIVE_TASKS}/{MAX_CONCURRENT}"
        )

        await msg.edit_text(text)

    ACTIVE_TASKS -= 1
    await msg.edit_text("✅ TASK COMPLETED 🎉")

# CLEANUP (optional)
async def cleanup(context):
    pass

def main():
    app = ApplicationBuilder().token("PUT_YOUR_NEW_TOKEN_HERE").build()

    USERS[MAIN_ADMIN] = float("inf")

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("run", run))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
