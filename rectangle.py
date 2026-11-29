class rectangle():
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width
    def rectangle_area(self):
        return self.lenght * self.width
new_rectangle = rectangle(12, 10)
print("Dimension of  rectangle - lenght : %d width : %d" % (new_rectangle.lenght, new_rectangle.width))
print("Area of rectangle is : %d " % new_rectangle.rectangle_area)