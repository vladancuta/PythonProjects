import turtle


class Point:
    """
        Blueprint of a Point type
    """
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, rectangle):
        if rectangle.point1.x < self.x < rectangle.point2.x \
        and rectangle.point1.y < self.y < rectangle.point2.y:
            return True
        else:
            return False

    def distance_to_point(self, point2):
        dif_x = abs(point2.x-self.x)
        dif_y = abs(point2.y-self.y)
        return (dif_x ** 2 + dif_y**2) ** 0.5


class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

class GuiRectangle(Rectangle):

    def __init__(self, rectangle):
        self.point1 = rectangle.point1
        self.point2 = rectangle.point2

    #GuiRectangle mosteneste clasa rectangle
    def draw(self, canvas):
        canvas.penup()  # mut coordonatele fara sa desenez ceva
        canvas.goto(self.point1.x, self.point1.y)  # mergi la o anumita coordonata
        canvas.pendown()  # de aici incepe sa deseneze
        canvas.forward(self.point2.x - self.point1.x)  # move 100px
        canvas.left(90)  # turn90 deg left
        canvas.forward(self.point2.y - self.point1.y)
        canvas.left(90)
        canvas.forward(self.point2.x - self.point1.x)
        canvas.left(90)
        canvas.forward(self.point2.y - self.point1.y)

class GuiPoint(Point):
    def draw(self, canvas, size= 5, color= 'red'):
        canvas.penup()
        canvas.goto(self.x, self.y)
        canvas.pendown()
        canvas.dot(size, color)