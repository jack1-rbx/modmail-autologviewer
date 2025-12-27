import discord
from discord.ext import commands


class AutoLogViewer(commands.Cog):
    """Automatically sends the log viewer link to the user when a thread closes"""

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_thread_close(
        self,
        thread,
        closer,
        silent,
        delete_channel,
        message,
        scheduled
    ):
        if not thread.recipient:
            return

        try:
            log = await self.bot.api.get_log(thread.channel.id)
        except Exception:
            return

        log_url = log.get("url")
        if not log_url:
            return

        content = (
            "🔒 **Thread Closed**\n\n"
            "Thanks for contacting the moderation team.\n\n"
            f"📄 **Conversation logs:**\n{log_url}\n\n"
            "Replying will create a new Modmail thread."
        )

        try:
            await thread.recipient.send(content)
        except discord.Forbidden:
            pass


async def setup(bot):
    await bot.add_cog(AutoLogViewer(bot))
