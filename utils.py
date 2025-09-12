async def mention_all_users(client, chat_id, bot_id, event, use_lightning_format=False):
    # Получаем список участников чата
    all_participants = await client.get_participants(chat_id)
    user_who_sent = await event.get_sender()
    user_name = user_who_sent.username

    mentions = []
    for user in all_participants:
        if user != user_who_sent:
            if user.bot:
                continue
            # Формируем упоминания через username, если есть, иначе через ссылку на user id
            if user.username:
                mentions.append(f"@{user.username}")
            else:
                mentions.append(f"[{user.first_name}](tg://user?id={user.id})")

    if not mentions:
        await event.reply("Нет участников для упоминания.")
        return

    if not use_lightning_format:
        # Формируем сообщение с упоминаниями всех пользователей
        text = (
            "Важное оповещение!\n" +
            f"От: {user_who_sent.first_name} {user_who_sent.last_name} (@{user_name})\n" +
            f"Сообщение: {event.raw_text.replace("@all", "").replace("/all ", "")}\n" +
            " ".join(mentions)
        )
        await client.send_message(chat_id, text)
    else:
        # Формат сообщения \"молния\" с дублированием
        text = (
            "⚡️Важное оповещение⚡️\n" +
            f"От: {user_who_sent.first_name} {user_who_sent.last_name} (@{user_name})\n" +
            f"Сообщение: {event.raw_text.replace("@everyone", "").replace("/everyone", "")}\n" +
            " ".join(mentions)
        )
        await client.send_message(chat_id, text)