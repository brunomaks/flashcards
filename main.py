import os
import json
import utils
from Flashcard import Flashcard
from Word import Word
from fsrs import Scheduler, Rating


if __name__ == "__main__":
    scheduler = Scheduler()
    
    # No progress yet: load words
    words = utils.deserialize('words.tsv')

    flashcards = []
    for word in words:
        fc = Flashcard(**word.__dict__)
        flashcards.append(fc)
    # Should be sorted

    fc = flashcards[273]

    print("Card before: ", fc.__dict__)

    print(f"Your word is: '{fc.dict_form}'")
    try:
        score = int(input(f"{"Please enter the score from 1 to 4"}\n"))
        if score < 1 and score > 4:
            raise Exception()

        rating = None
        match(score):
            case 1: 
                rating = Rating.Easy
            case 2: 
                rating = Rating.Good
            case 3: 
                rating = Rating.Again
            case 4: 
                rating = Rating.Hard

    except:
        print("Input must be a number from 1 to 4")

    # Dont forget to always replace the instance
    fc = fc.review(scheduler, rating)

    print("Card after: ", fc.__dict__)

    