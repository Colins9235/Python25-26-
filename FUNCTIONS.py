import turtle

bob=turtle.Turtle()

turtle.colormode(255) 
from random import randint



#rectangle
def rectangle( side1 , side2 ):
    for times in range(2):
        bob.forward( side1 )
        bob.left(90)
        bob.forward( side2 )
        bob.left(90)

#polygon
def polygon( sides , distance , width , color ):
    bob.color(color)
    bob.width(width)
    for times in range( sides ):
        bob.forward( distance )
        bob.left( 360/sides )

#comet
def comet ( color , times , distance , angle ):
    bob.color( color )
    for times in range( 10 ):
        bob.forward( distance )
        bob.width( times*2 ) 
        bob.left( angle )

#jump
def jump ( x , y ):
    bob.penup()
    bob.goto( x, y )
    bob.pendown() 


#stair 
def stair( color , amount , distance , angle ):
    bob.color(color)
    for times in range( amount ):
        bob.forward( distance )
        bob.left( angle )
        bob.forward( distance )
        bob.right( angle )


#spiral 
def spiral(color, times , distance , angle ):
    for times in range(times):
       comet(color, times , distance , angle )
       bob.width(1)
       jump(0,0)


#spiral2
def spiral2(color, times , angle ):
    bob.color(color)
    for times in range(times):
        bob.left(angle)
        bob.forward(times*2)


#flower
def flower( ):

    bob.width(15)
    bob.color("green")
    bob.right(90)
    bob.forward(400)
    bob.width(1)
    bob.home()

    times = randint( 2 , 3 ) 

    for times in range(times):
    
        r = randint( 0 , 255 )
        g = randint( 0 , 255 )
        b = randint( 0 , 255 )
        color = ( r , g , b )
    
        spiral( color , 18 , 20 , 10 )
        bob.left(6)


    bob.home()
    bob.color("yellow")
    bob.width(40)
    bob.forward(1)

        





