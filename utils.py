from Word import Word
from Flashcard import Flashcard

def serialize(words, path):
    with open(path, "w", encoding="utf-8") as f:
        for word in words:
            f.write(word.serialize() + '\n')

def deserialize(path):
    words = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            words.append(Word.deserialize(line))

    return words

def save_deck(cards, path):
    with open(path, "w", encoding="utf-8") as f:
        for c in cards:
            f.write(c.serialize() + "\n")

def load_deck(path):
    with open(path, encoding="utf-8") as f:
        return [Flashcard.deserialize(line) for line in f if line.strip()]
