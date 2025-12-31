from graphics import rectangle,circle 
from graphics.threeD import cuboid,sphere 
length=4 
breadth=3 
print("area of a rectangle=",rectangle.area(length,breadth)) 
print("perimeter of a rectangle=",rectangle.perimeter(length,breadth)) 
radius=5 
print("area of a circle=",circle.area(radius)) 
print("perimeter of a circle=",circle.perimeter(radius)) 
#using cuboid module from subpackage from 3D graphics 
length=4 
width=5 
height=6 
print("surfasce area of a cuboid=",cuboid.surfacearea(length,width,height)) 
print("volume of a cuboid=",cuboid.volume(length,width,height)) 
radius=3 
print("surface area of a sphere=",sphere.surfacearea(radius)) 
print(" volume of a sphere=",sphere.volume(radius))
#program 2
from graphics import arithmetic 
x = 10 
y = 5 
print("Addition:", arithmetic.add(x, y)) 
print("Subtraction:", arithmetic.subtract(x, y)) 
print("Multiplication:", arithmetic.multiply(x, y)) 
print("Division:", arithmetic.divide(x, y)) 