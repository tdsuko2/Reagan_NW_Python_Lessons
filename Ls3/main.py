
# ## This, More Li- I mean Sequence c: Function ###

# # This weird guy named Allen's Grocery list. Also some dialogue :D ##

# Fruits = ["Apple", "Orange", "Banana", "Pear", "Grapes"]
# Greens = ["Tomato", "Pepper", "Lettuce", "Potato", "Carrot"]
# Non_Living = ["Mushroom"]
# Grocery_list = [Fruits, Greens, Non_Living, "Milk", "Flour", "Sugar", "Butter",]

# print("We've got " + str(Grocery_list))

# Grocery_list[4] = "Flower"
# Grocery_list.insert(3, "Brown sugar")
# Fruits.append("Grapes")
# Grocery_list.remove(Non_Living)

# print("Oops wait, this is the correct one " + str(Grocery_list))

## Exam. If score is >70, REMEDIAL!!!!!!!!!!!!##

# Score = [75, 50, 80, 45, 65, 90, 100]

# Score.sort()
# print("Okay class, these are the exam scores ", Score)

# Remedial = Score[0:3]
# Passed = Score[3:]

# print("These are the ones who got remedial" + str(Remedial))
# print("And these are the ones who passed" + str(Passed))

##Dictionary##

# song = {
#     "Title"          : "All Of It",
#     "Singer"         : "John Legend",
#     "Year Released" : "2013"
# }

# print("Title          : " + song["Title"])
# print("Singer         : " + song["Singer"])
# print("Year Realeased : " + song["Year Released"])

# song.update({"Genre"  : "R&B Soul"})
# del song["Singer"]
# song["Title"] = "We Loved It"

# print(" ")
# print("Title          : " + song["Title"])
# # print("Singer         : " + song["Singer"])
# print("Year Realeased : " + song["Year Released"])
# print("Genre          : " + song["Genre"])

## My school project ##

# def thanks():
#   print("Thank you for your purchase!")
# def Peaceparty():
#   for i in range(1):
#     print("You want to make a peace party with Ahmad Sahroni so that he won't ask Kenneth Brayden to eat you... Choose your items:")
#     print("1. Agus Buntung's limbs $6")
#     print("2. Jeanice's soft cookies $99")
#     print("3. Diddy meat $0")
#     print("4. Kimi Clown (PLZ TAKE HIM FOR FREE)")
#     print("5. Sea Cucumber $40")
#     Peace_Party = input("Which one will you pick? (tax: $5)")
#     if Peace_Party == "Agus Buntung's limbs" or "agus buntung's limbs" or "agus buntungs limbs" or "agusbuntungslimbs" or "1":
#       print("Result : $" + str(int(6 + 5)))
#       thanks()
#     elif Peace_Party == "Jeanice's soft cookies" or "jeanices soft cookies" or "jeanice'ssoftcookies" or "2":
#       print("Result: $" + str(int(99 + 5)))
#       thanks()
#     elif Peace_Party == "Diddy meat":
#       print("Result: $" + str(int(0 + 5)))
#       thanks()
#     elif Peace_Party == "Kimi Clown":
#       print("THANK YOU FOR TAKING HIM! HE DIDNT HELP US MAKE THIS AT ALL😭")
#     elif Peace_Party == "Sea Cucumber":
#       print("Result: $" + str(int(40 + 5)))
#       thanks()
# def StoryLikeness():
#   for Item_to_Choose in range(1):
#     story_likeness = input("Do you like the story?")
#     print("THANK YOU FOR YOUR ANSWER!")
# def Story():
#   print("You enter Ahmad Sahroni's house. you plan to rob his house. Here are the items you can pick (use the OG names, not numbers)")
#   print("1. Gun (don't choose it)")
#   print("2. Flamethrower")
#   print("3. Grenade")
#   print("4. Chainsaw")
#   print("5. Ironman Costume")
#   print("6. Reagan Njoto")
#   Item_to_Choose = input("You can pick what item you need to rob the house with.")
#   if Item_to_Choose == "Gun" or "gun" or "1":
#     print("The gun is cheap and Ahmad Sahroni's mentality is getting bad because he is not confident. But he manages to defeat you with his army.")
#     StoryLikeness()
#     Peaceparty()
#   elif Item_to_Choose == "Flamethrower" or "flamethrower" or "2":
#     print("You flamethrowed Ahmad Sahroni's house, but he hid in his secret base. The government knew about what you did and put you to jail for life because Ahmad Sahroni lied that he almost died in his bathroom ")
#     StoryLikeness()
#     Peaceparty()
#   elif Item_to_Choose == "Grenade" or "grenade" or "3":
#     print("The grenade became Ariana Grenade and she ran away to his house and Ahmad Sahroni paid her to sing the whistle note in our ears until it explodes like a grenade")
#     StoryLikeness()
#     Peaceparty()
#   elif Item_to_Choose == "Chainsaw" or "chainsaw" or "4":
#     print("When we want to chainsaw Ahmad Sahroni, Agus Buntung and his army suddenly came and he ordered his army to slice all of our limbs and Agus buntung take our limbs for himself. Ahmad Sahroni and Agus lived happily ever after.")
#     StoryLikeness()
#     Peaceparty()
#   elif Item_to_Choose == "Ironman Costume" or "ironmancostume" or "ironman costume" or "5":
#     print("We want to give up, but Tony Stark suddenly came up to us and gave us his one and only IRONMAN COSTUME. We thanked him ALOT and got back to work, we tried putting it on but failed. Tony Stark gave us a hand, but we refused because we are too sigma. Eventually, we made Kenneth Brayden to use it and he accidentally pressed the auto-shoot button🙄🙏. Then the costume shot lasers everywhere and when Kenneth tried to turn it off, it shot his face and then our whole team. So now, Kenneth is dead, and the team got no limbs")
#     StoryLikeness()
#     Peaceparty()
#   elif Item_to_Choose == "Reagan Njoto" or "reagan njoto" or "reagannjoto" or "6":
#     print("We were out of backup weapons and were about to lose until...REAGAN NJOTO JUMPED DOWN FROM OUTER SPACE AND SAVED US! His jump caused and earthquake that made Ahmad Sahroni fell from the 67th floor of his house. We were cheering on for Reagan and he ate Ahmad Sahroni and left no crumbs😋")
#     StoryLikeness()
#     print("There is no peace party, because WE WON!! GOOD JOB")
#   else:
#     print("Oops! We couldn't process your answer, try again...")
#     Story()
# Story()

## Random Module ##

# import random

# N1 = ["Super", "Mighty", "Fantastic", "Electric", "Swift", "Newbie"]
# N2 = ["Dragon", "Warrior", "Ninja", "Wizard", "Champion", "Master"]

# NF = random.choice(N1)
# NS = random.choice(N2)
# RN = random.randint(0, 50)

# print(NF + "_" + NS + str(RN))

##Loops##

StudyGroup = ["Jamie", "Emily", "Sofia", "Ethan", "Reynold", "Harry", "Niki"]

# for i in range (4):
#     print(StudyGroup[i])

# i = 0
# while i < 4:
#     print(StudyGroup[i])
#     i += 1

## MORE ABOUT LOOPS!! ##

# for x in range (5):
#     print("Hello World")

# N = "Neilvin Andrison"

# for x in range (100):
#     print("Hello " + N + "!")

