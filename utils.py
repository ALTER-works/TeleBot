async def mention_all_users(client, chat_id, bot_id, event, use_lightning_format=False):
    # Gets the list of chat participants
    all_participants = await client.get_participants(chat_id)
    user_who_sent = await event.get_sender()
    user_name = user_who_sent.username

    mentions = []
    for user in all_participants:
        if user != user_who_sent:
            if user.bot:
                continue
            if user.username:
                mentions.append(f"@{user.username}")
            else:
                mentions.append(f"[{user.first_name}](tg://user?id={user.id})")

    if not mentions:
        await event.reply("Нет участников для упоминания.")
        return

    if not use_lightning_format:
        # Creates the message with @all tag
        text = (
            "Важное оповещение!\n" +
            f"От: {user_who_sent.first_name} {user_who_sent.last_name} (@{user_name})\n" +
            f"Сообщение: {event.raw_text.replace("@all", "").replace("/all ", "")}\n" +
            " ".join(mentions)
        )
        await client.send_message(chat_id, text)
    else:
        # Creates the message with @everyone tag
        text = (
            "⚡️Важное оповещение⚡️\n" +
            f"От: {user_who_sent.first_name} {user_who_sent.last_name} (@{user_name})\n" +
            f"Сообщение: {event.raw_text.replace("@everyone", "").replace("/everyone", "")}\n" +
            " ".join(mentions)
        )
        await client.send_message(chat_id, text)