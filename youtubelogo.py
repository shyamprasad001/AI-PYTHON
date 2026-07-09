import turtle

def draw_youtube_logo():
    # 1. Setup the screen
    screen = turtle.Screen()
    screen.title("YouTube Logo Animation")
    screen.bgcolor("white")
    
    # 2. Create and configure the turtle
    yt = turtle.Turtle()
    yt.shape("turtle")
    yt.speed(3) # Adjust speed (1 = slow, 10 = fast, 0 = instant)
    
    # 3. Draw the red rounded rectangle
    yt.penup()
    yt.goto(-70, 70) # Start position at the top left (before the curve)
    yt.pendown()
    yt.color("#FF0000", "#FF0000") # YouTube Red outline and fill
    
    yt.begin_fill()
    
    # Top edge and top-right curve
    yt.forward(140)
    yt.circle(-30, 90)
    
    # Right edge and bottom-right curve
    yt.forward(80)
    yt.circle(-30, 90)
    
    # Bottom edge and bottom-left curve
    yt.forward(140)
    yt.circle(-30, 90)
    
    # Left edge and top-left curve
    yt.forward(80)
    yt.circle(-30, 90)
    
    yt.end_fill()
    
    # 4. Draw the white play triangle
    yt.penup()
    yt.goto(-15, 30) # Start at the top vertex of the triangle
    yt.pendown()
    yt.color("white", "white")
    
    yt.begin_fill()
    yt.goto(35, 0)    # Pointing to the middle right
    yt.goto(-15, -30) # Down to the bottom vertex
    yt.goto(-15, 30)  # Back to the start to close the shape
    yt.end_fill()
    
    # 5. Hide the turtle and keep the window open
    yt.hideturtle()
    screen.mainloop()

if __name__ == "__main__":
    draw_youtube_logo()
