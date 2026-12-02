from fsrs import Card, State
from Word import Word
import json
import datetime

class Flashcard(Word, Card):
    def __init__(self, dict_form, level, freq, trans=None, pos=None, **card_kwargs):
        Word.__init__(self, dict_form, level, freq, trans, pos)
        Card.__init__(self, **card_kwargs)

    def serialize(self):
        return json.dumps(
            {
                "word": {
                    "dict_form": self.dict_form,
                    "level": self.level,
                    "freq": self.freq,
                    "trans": self.trans,
                    "pos": self.pos,
                },
                "card": Card.to_dict(self),
            },
            ensure_ascii=False # keeps å, ä, ö
        )

    @staticmethod
    def deserialize(line):
        data = json.loads(line)
        return Flashcard.from_dict(data)

    @classmethod
    def from_dict(cls, data):
        word = data["word"]
        card = data["card"]

        # Convert the card fields according to docs
        card["due"] = datetime.fromisoformat(card["due"])
        card["last_review"] = (
            datetime.fromisoformat(card["last_review"])
            if card["last_review"] else None
        )
        card["state"] = State(card["state"])

        return cls(**word, **card)