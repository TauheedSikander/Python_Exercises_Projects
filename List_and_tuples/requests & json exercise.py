import json
import requests
import time
import html

from numpy.f2py.f90mod_rules import options

score = 0
end_game = ""
start_game = input("Press any button to continue: ")
flag = True
print("\n----- QUIZ -----")

while flag:
 r = requests.get("https://opentdb.com/api.php?amount=1&category=18&difficulty=medium&type=multiple")
 if r.status_code == 429:
     time.sleep(3)

 data = r.json()
 question_data = data["results"][0]

 question = question_data["question"]
 answer = question_data["correct_answer"]
 incorrect_answers = question_data["incorrect_answers"]
 options = question_data["incorrect_answers"]
 options.append(answer)

 print(html.unescape(question))

 for options in options:
     print(options)

 user_answer = input("Type you answer: ")

 if user_answer.lower() == answer.lower():
     score = score + 1
     print("Correct!!! Do you want to play again? Type 'quit' to exit.")
     end_game = input("")
 else:
     print("Wong!!! Do you want to play again? Type 'quit' to exit.")
     end_game = input("")

 if end_game.lower() == "quit":
     print("Score: ",score)
     print("thanks for playing :) Bye!!")
     break
