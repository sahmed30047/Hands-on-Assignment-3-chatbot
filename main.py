from django.core.management.base import BaseCommand
from chatbot.bot import create_bot
from chatterbot.conversation import Statement

class Command(BaseCommand):
    help = 'Start a terminal-based chat with the bot'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting chat client. Type "exit" to quit.'))
        bot = create_bot()

        while True:
            try:
                user_input = input('user: ')
                if user_input.lower() == 'exit':
                    self.stdout.write(self.style.SUCCESS('Exiting chat client.'))
                    break
                if not user_input.strip():
                    self.stdout.write(self.style.WARNING('Please enter a valid message.'))
                    continue
                # Get bot response
                response = bot.get_response(Statement(text=user_input))
                self.stdout.write(f'bot: {response.text}')
            except KeyboardInterrupt:
                self.stdout.write(self.style.SUCCESS('\nExiting chat client.'))
                break
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error: {e}'))
