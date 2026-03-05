# city_list = ["New York City", "Los Angeles", "Chicago", "Houston", "Pheonix", "Philadelphia", "San Antonio", "San Diego","Dallas", "San Jose"]
# for i in range(1,10,2):
#     print(city_list[i])

# full_name = input("What is your NAME?  ")
# loop =      input("How many TIMES do you want to REPEAT?  ")

# for i in range(int(loop)):
#     print("HI! " + str(full_name))

# i = 100000
# while not i < 0:
#     print(i)
#     i -= 1

import turtle
t = turtle.Pen()
t.shape("circle")
t.pencolor("blue")
t.speed("fast")
for x in range(6):
    for x in range(3):
        t.forward(100)
        t.right(120)
    t.forward(100)
turtle.done()

