from turtle import Screen, Turtle
from snake import Snake
import time
from food import Food
from scoreboard import Scoreboard
screen = Screen()

screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(snake.up, "Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.right, "Right")
screen.onkey(snake.left, "Left")

SCORE = 0
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    # Check if snake hit the border
    if snake.hit_border():
        game_is_on = False
        scoreboard.game_over()

    snake.move()

    # Detect the collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    if snake.collision_with_tail():
        game_is_on = False
        scoreboard.game_over()
















screen.exitonclick()