import pyjokes
import random
import json

def number():
    print("GUESS A NUMBER BETWEEN 1-100")
    choice = [1,8,15,4,20,68,69,45,78,99,53]
    choices = random.choice(choice)
    attempt = 0

    while True:
        inp = int(input())
        attempt += 1
        if inp > choices:
            print("TOO HIGH")
        elif inp < choices:
            print("TOO LOW")
        else:
            print(f"YOU GUESSED RIGHT! COMPUTER CHOSE {choices}")
            break
    print(f"YOUR TOTAL ATTEMPTS {attempt}")

def run_quiz(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:   # ✅ added encoding
            questions = json.load(f)
    except FileNotFoundError:
        print("❌ Quiz file not found!")
        return
    except UnicodeDecodeError:
        print("❌ Encoding error! Try saving the JSON file as UTF-8.")
        return

    score = 0
    random.shuffle(questions)

    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)
        ans = input("Your answer (A/B/C/D or EXIT to quit): ").upper()

        if ans == "EXIT":
            break
        elif ans == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {q['answer']}\n")

    print(f"Final Score: {score}/{len(questions)}")

def play_rps():
    choices = ["rock", "paper", "scissors"]
    user_choice = input("Choose rock, paper, or scissors: ").lower()
    bot_choice = random.choice(choices)
    print(f"Bot chose: {bot_choice}")

    if user_choice == bot_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and bot_choice == "scissors") or \
         (user_choice == "paper" and bot_choice == "rock") or \
         (user_choice == "scissors" and bot_choice == "paper"):
        print("You win!")
    else:
        print("You lose!")

def jokes():
    print(pyjokes.get_joke())

def maths():
    inp = input("Enter a math expression: ")
    try:
        result = eval(inp)
        print("Result:", result)
    except:
        print("Invalid expression, please try again.")

# Greeting
greet = ["Hey, how are you today?", "What can I help you with?", "Hello, I am your chatbot!"]
print(random.choice(greet))

while True:
    inp = input("Choose : Games / Jokes / Maths / Pyq / Exit ").lower()

    if inp == "games":
        game = input("Rock paper scissors / Guessing game ").lower()
        if game == "rock paper scissors":
            play_rps()
        elif game == "guessing game":
            number()
        else:
            print("Invalid game choice.")

    elif inp == "jokes":
        jokes()

    elif inp == "maths":
        maths()

    elif inp == "exit":
        print("GOOD BYE!")
        break

    elif inp == "pyq":
        print('''PREVIOUS YEAR QUESTION PAPER 
              1 DEC 2022 , SHIFT 1,
              3 MARCH 2020 , SHIFT 3,
              9 SEP 2024 , SHIFT 1,
              11 APRIL 2022 , SHIFT 1,
              12 SEP 2025 , SHIFT 1,
              14 JULY 2023 , SHIFT 1,
              17 SEP 2025 , SHIFT 1,
              26 SEP 2024 , SHIFT 1,
              27 JULY 2023 , SHIFT 3,
              27 JULY 2023 , SHIFT 2
        ''')
        inpu = input("ENTER DATE : ")
        inp2 = input("ENTER MONTH : ").lower()
        inps = input("ENTER YEAR : ")
        inpe = input("ENTER SHIFT : ")

        # Map inputs to filenames
        if inpu == "12" and inp2 == "sep" and inps == "2025" and inpe == "1":
            run_quiz("12_sep_shift1_25_pyq.json")
        elif inpu == "9" and inp2 == "sep" and inps == "2024" and inpe == "1":
            run_quiz("9_sep_shift1_24_pyq.json")
        elif inpu == "27" and inp2 == "july" and inps == "2023" and inpe == "2":
            run_quiz("27_july_shift2_23_pyq.json")
        elif inpu == "1" and inp2 == "dec" and inps == "2022" and inpe == "1":
            run_quiz("1_dec_2022_s1_pyq.json")
        elif inpu == "11" and inp2 == "april" and inps == "2022" and inpe == "1":
            run_quiz("11_april_2022_s1_pyq.json")
        elif inpu == "3" and inp2 == "march" and inps == "2020" and inpe == "3":
            run_quiz("3_march_2020_s3_pyq.json")
        elif inpu == "17" and inp2 == "sep" and inps == "2025" and inpe == "1":
            run_quiz("17_sep_2025_s1_pyq.json")
        elif inpu == "14" and inp2 == "july" and inps == "2023" and inpe == "1":
            run_quiz("14_july_2023_s1_pyq.json")
        elif inpu == "26" and inp2 == "sep" and inps == "2024" and inpe == "1":
            run_quiz("26_sep_2024_s1_pyq.json")
        else:
            print("NOT AVAILABLE!")

    else:
        print("INVALID INPUT")
