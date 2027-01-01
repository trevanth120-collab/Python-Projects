
import turtle
import random

# Create the game window
screen = turtle.Screen()
screen.title("Turtle Race Game")
screen.setup(width=800, height=500)
screen.bgcolor("lightyellow")

# Available turtle colours
colors = ["red", "blue", "green", "orange", "purple", "pink"]

# Ask the player to predict the winner
print("===== TURTLE RACE GAME =====")
print("Available turtles:", ", ".join(colors))

while True:
    user_bet = input("Which turtle will win? ").lower().strip()

    if user_bet in colors:
        break

    print("Invalid choice! Choose a colour from the list.")

# Create turtle racers
racers = []

starting_y = -150

for color in colors:
    racer = turtle.Turtle()
    racer.shape("turtle")
    racer.color(color)
    racer.penup()
    racer.goto(x=-350, y=starting_y)
    racers.append(racer)
    starting_y += 60

# Start the race
race_on = True
winner = None

while race_on:
    for racer in racers:
        distance = random.randint(1, 10)
        racer.forward(distance)

        if racer.xcor() >= 350:
            winner = racer.pencolor()
            race_on = False
            break

# Display the result
print("\n===== RACE FINISHED =====")
print("Winner:", winner.upper())

if user_bet == winner:
    print("Congratulations! Your prediction was correct!")
else:
    print("Sorry! Your prediction was incorrect.")

# Display winner on the game window
result = turtle.Turtle()
result.hideturtle()
result.penup()
result.goto(0, 190)
result.write(
    f"Winner: {winner.upper()}",
    align="center",
    font=("Arial", 20, "bold")
)

# Keep the window open
screen.mainloop()
