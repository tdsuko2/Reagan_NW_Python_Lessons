# def hello():
#     print("Welcome to the world of Python programming!")
#     print("This is a simple function that prints a welcome message.")
#     print("You can call this function to see the message again.")
#     print("Functions are reusable blocks of code that perform a specific task.")
#     print("In this case, the task is to print a welcome message.")
#     print("You can modify this function to print different messages or perform other tasks.")
#     print("Feel free to experiment with functions and see how they work!")
#     print("Functions can also take parameters to make them more flexible.")
#     print("For example, you could modify this function to take a name as a parameter and greet the user by name.")
#     print("Functions are an essential part of programming and help you organize your code better.")
#     print("Now, let's call the function to see the welcome message!")
#     print("Calling the hello() function...")
#     print("Hello, welcome to Python programming!")
#     print("This is the end of the hello() function.")
#     print("You can call this function again to see the message once more.")
#     print("Thank you for using the hello() function!")
#     print("Goodbye!")
#     print("This is the end of the program.")
#     print("Feel free to explore more functions and programming concepts!")
#     print("Have a great day programming in Python!")
#     print("Remember, practice makes perfect when it comes to programming!")
#     print("Keep learning and experimenting with code to become a better programmer!")
#     print("Don't be afraid to make mistakes, as they are part of the learning process!")
#     print("Happy coding!")
# hello()

# no = [53,23,9,70,12]
# print("Maximum VALUE: " + str(max(no)))
# print("Minimum VALUE: " + str(min(no)))

# print("words in capital letters".upper())
# print("words in lowercase letters".lower())

# letters = "I really love to learn about something!"
# print(letters.replace("something", "python"))

# score = [70, 85, 90, 65, 80]
# total = 0
# scorelen = len(score)

# for score in score:
#     total+=score
# average = total / scorelen
# if average >= 65:
#     status = "PASSED"
# else:
#     status = "FAILED"
# print("Your AVERAGE SCORE is: " + str(average) + ", and you have: " + str(status))

# stillguessing = False
# attempt=0
# score = 0
# def checkguess():
#     global score
#     global answer
#     stillguessing=True
#     attempt=0
#     while stillguessing and attempt<3:
#         guess = input("GUESS here:    ")
#         if guess.lower() == answer.lower():
#             print("CORRECT ANSWER!")
#             score += 1
#             stillguessing=False
            
#         else:
#             if attempt<2:
#                 print("WRONG ANSWER! TRY AGAIN!")
#             attempt+=1
            
# print("COUNTRY GUESSING GAME!")
# score=0
# print("By POPULATION, what is the SECOND most LARGEST country?")
# answer="I"
# checkguess()
# print("What COUNTRY has a UNICORN as its NATIONAL ANIMAL?")
# answer="S"
# checkguess()
# print("What COUNTRY has BAHT as its CURRENCY?")
# answer="T"
# checkguess()
import math
questions = {
    "By POPULATION, what is the SECOND most LARGEST country?": "India",
    "What COUNTRY has a UNICORN as its NATIONAL ANIMAL?": "Scotland",
    "What COUNTRY has BAHT as its CURRENCY?": "Thailand",
    "What COUNTRY is considered the MOST cleanest (Based on most polls)?": "Japan",
    "By SIZE, What COUNTRY is the largest—Including oceans?": "Indonesia"
}

def QnA():
    global score
    stillguessing = True
    attempt = 0
    
    for question, answer in questions.items():
        print(question)
        while stillguessing and attempt < 3:
            guess = input("GUESS here ====>    ")
            if guess.lower() == answer.lower():
                print("CORRECT ANSWER!                 ")
                score += 1
                stillguessing = False
            else:
                if attempt < 2:
                    print("WRONG ANSWER!                 ")
                attempt += 1
        stillguessing = True
        attempt = 0

score = 0
print("⁕⁕!COUNTRY GUESSING GAME!⁕⁕")
QnA()
print("Your SCORE is:  " + str(math.ceil(score/5*100)) + "%!")