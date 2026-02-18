from random import randint
from shapes import Rectangle, Point, GuiRectangle, GuiPoint
import turtle

p1 = Point(randint(0,399), randint(0,399))
p2 = Point(randint(p1.x,400), randint(p1.y,400))

rectangle = Rectangle(p1, p2)

print("rectangle coordinates: ", rectangle.point1.x, " ", rectangle.point1.y , "and ",
      rectangle.point2.x, " ", rectangle.point2.y)

user_point= Point(float(input("x: ")),
                  float(input("y: ")))

print("point in rectangle" if user_point.falls_in_rectangle(rectangle) else "point not in rectangle")

gui_rectangle = GuiRectangle(rectangle)
canvas = turtle.Turtle()
gui_point = GuiPoint(user_point.x, user_point.y)

gui_rectangle.draw(canvas= canvas)
gui_point.draw(canvas= canvas)
turtle.done()
