from turtle import *
class face():
    def __init__(self, xpos, ypos):
        self.size = 90
        self.coord = (xpos, ypos)
        self.nosesize = 'small'
    def set_size(self, radius):
        self.size = radius
    def draw(self):
        self.gohome()
        pensize(3)
        speed(0)
        self.drawoutline()
        self.draweye(135)
        self.draweye(45)
        self.drawnose()
        self.drawmuth()
        pensize(5)
    def gohome(self):
        penup()
        goto(self.coord)
        setheading(0)
    def drawoutline(self):
        penup()
        forward(self.size)
        left(90)
        pendown()
        circle(self.size)
        self.gohome()
    def draweye(self, eye):
        penup()
        left(turn)
        forward(self.size/2)
        pendown()
        dot(self.size/10)
        self.gohome()
    def drawnose(self):
        if self.nosesize == 'large':
           dot(self.size/2, 'gray')
        elif self.nosesize == 'small':
           dot(self.size/6, 'gray')
        self.gohome
fi = face(0, 0)
fi.draw()
showturtle()
done()

        

