from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

def create_bot():
    bot = ChatBot(
        'TerminalBot',
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        logic_adapters=[
            'chatterbot.logic.BestMatch',
            'chatterbot.logic.MathematicalEvaluation',
            'chatterbot.logic.TimeLogicAdapter'
        ],
        database_uri='sqlite:///database.sqlite3'
    )
    # Train the bot with English corpus
    trainer = ChatterBotCorpusTrainer(bot)
    trainer.train('chatterbot.corpus.english')
    return bot
