"""
Simple Q&A chatbot using ChatterBot
Author: Kevin Chemutai
Course: MSCS-633 Advanced Artificial Intelligence
"""

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer


def create_chatbot():
    """
    Create and train the chatbot.
    """

    chatbot = ChatBot(
        "KevinBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        logic_adapters=[
            "chatterbot.logic.BestMatch"
        ],
        database_uri="sqlite:///db.sqlite3"
    )

    trainer = ChatterBotCorpusTrainer(chatbot)

    # Train using English conversation corpus
    trainer.train("chatterbot.corpus.english")

    return chatbot