class Shape:
    def __init__(self,name,properties):
        self.name = name
        self.properties = properties
    
    def whatShapeItIs(self):
        return f"this shape is {self.name}"
    


circule = Shape("circule",{"r":10})
square = Shape("Square",{"h":10,"w":20})

print(f"area of circule is {3.14*circule.properties["r"]*circule.properties["r"]}")
print(square.whatShapeItIs())