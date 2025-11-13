from FUNCTIONS import *

bob.speed( 0 )
turtle.tracer( 0 ) 

turtle.bgcolor("black")
'''
times = randint( 10 , 100 )
chance = randint( 1 , 2 )

for times in range( times ):

    r = randint( 0 , 255 )
    g = randint( 0 , 255 )
    b = randint( 0 , 255 )
    border = ( r , g , b )

    r = randint( 0 , 255 )
    g = randint( 0 , 255 )
    b = randint( 0 , 255 )
    fill = ( r , g , b ) 

    x = randint ( -300 , 300 )
    y = randint ( -300 , 300 )

    jump( x , y )

    sides = randint( 3 , 10 )
    dist = randint( 10 , 100 )
    width = randint( 5 , 10 )


    bob.begin_fill()
    polygon( sides , dist , width , border )
    bob.fillcolor( fill )
    bob.end_fill()
    
'''
'''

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

    


for times in range(20): 
    for times in range(255):
        r = randint( 0 , 255 )
        g = randint( 0 , 255 )
        b = randint( 0 , 255 )
        color = ( r , g , b )
        
        bob.begin_fill()
        polygon( 5 , 2 * times , 2 , color )
        bob.fillcolor(color)
        bob.end_fill()
        bob.left(2)


'''


for times in range(1): 
    for times in range(30):
        r = randint( 0 , 255 )
        g = randint( 0 , 255 )
        b = randint( 0 , 255 )
        color = ( r , g , b )

        x = randint ( -400 , 400 )
        y = randint ( -400 , 400 )

        jump( x , y )

        size = randint ( 10 , 100 )

        bob.color( "white" )
        bob.begin_fill( )
        bob.circle( size )
        bob.fillcolor( "white" )
        bob.end_fill( )
        bob.backward( 5 )

        bob.color( color )
        bob.begin_fill( )
        bob.circle( size )
        bob.fillcolor( color )
        bob.end_fill( )



        






    
    
