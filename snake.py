from turtle import Turtle

START_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
RIGHT = 0
LEFT = 180

class Snake:
	def __init__(self):
		self.segments = []
		self.create_snake()
		self.head = self.segments[0]

	def create_snake(self):
		for pos in START_POSITION:
			self.add_segment(pos)

	def add_segment(self, position):
		tim = Turtle()
		tim.penup()
		tim.shape("square")
		tim.color("white")
		tim.goto(position)
		tim.speed("normal")
		self.segments.append(tim)

	def extend(self):
		self.add_segment(self.segments[-1].position())

	def move(self):
		for segment in range(len(self.segments) - 1, 0, -1):
			new_x = self.segments[segment - 1].xcor()
			new_y = self.segments[segment - 1].ycor()
			self.segments[segment].goto(new_x, new_y)

		self.head.forward(MOVE_DISTANCE)

	def up(self):
		if self.head.heading() != DOWN:
			self.head.setheading(UP)
			self.move()

	def down(self):
		if self.head.heading() != UP:
			self.head.setheading(DOWN)

	def right(self):
		if self.head.heading() != RIGHT:
			self.head.setheading(RIGHT)

	def left(self):
		if self.head.heading() != LEFT:
			self.head.setheading(LEFT)

	def hit_border(self):
		if self.head.xcor() > 280 or self.head.xcor() < -280 or self.head.ycor() > 280 or self.head.ycor() < -280:
			return True
		else:
			return False

	#Detect collision with tail
	#If head collide with any segment in the tail it collide with tail
	def collision_with_tail(self):
		for segment in self.segments:
			if self.head == segment:
				return False
			if self.head.distance(segment) < 10:
				return True
			else:
				return False
		return False

