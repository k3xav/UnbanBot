from telethon.sync import TelegramClient, events
from telethon.tl.functions.channels import JoinChannelRequest

api_id = 26894893
api_hash = '3de45d45adc430a394412070f7d5af65'

client = TelegramClient('unban_bot_session', api_id, api_hash)

force_join_channel = 'yourchannelusername'  # Replace with your actual channel

@client.on(events.NewMessage)
async def handler(event):
    sender = await event.get_sender()
    user_id = sender.id

    try:
        await client(JoinChannelRequest(force_join_channel))
    except:
        await event.respond(f"🚫 To use this bot, please join @{force_join_channel} first.")
        return

    await event.respond(
        "👋 Welcome to the Perma Unban Bot!\n\n"
        "📩 Send your Gmail ID linked to the banned account.\n"
        "🖼️ Then send a screenshot of the ban message.\n"
        "🔢 Finally, your UID (Instagram username or numeric ID).\n\n"
        "✅ Once all 3 are received, we’ll begin the unban process."
    )

client.start()
print("🚀 Bot is running...")
client.run_until_disconnected()