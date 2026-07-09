import turtle
import time

# --- Configuration and Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
ANDROID_GREEN = (61, 220, 132)  # Hex: #3DDC84
TEXT_COLOR = (0, 0, 0)          # Black
EYE_COLOR = (255, 255, 255)     # White
BACKGROUND_COLOR = (255, 255, 255)

# --- Drawing Speed and Animation Pauses ---
DRAWING_SPEED = 3      # 1-10 (Lower is slower, closer to a human drawing speed)
COMPONENT_PAUSE = 1.0  # Seconds to pause after major sections

# --- Helper Functions ---

def setup_screen():
    """Sets up the Turtle screen and color mode properly."""
    screen = turtle.Screen()
    screen.colormode(255) 
    screen.bgcolor(BACKGROUND_COLOR)
    screen.title("Android Logo - Step-by-Step Drawing")
    screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    return screen

def go_to(turtle_obj, x, y):
    """Moves the turtle to specific coordinates without drawing a line."""
    turtle_obj.penup()
    turtle_obj.goto(x, y)
    turtle_obj.pendown()

def draw_android_head(turtle_obj, radius, center_y):
    """Animates the drawing of the Android robot's head (the dome)."""
    turtle_obj.pensize(2)
    
    # Position turtle at the bottom right corner of the head base
    go_to(turtle_obj, radius, center_y) 
    turtle_obj.setheading(90) # Face North to arc over to the left

    turtle_obj.pencolor(ANDROID_GREEN)
    turtle_obj.fillcolor(ANDROID_GREEN)
    turtle_obj.begin_fill()
    
    # Draw the semi-circle dome
    turtle_obj.circle(radius, 180) 
    # Close the flat bottom base
    turtle_obj.left(90)
    turtle_obj.forward(2 * radius) 
    
    turtle_obj.end_fill()
    time.sleep(COMPONENT_PAUSE)

def draw_eyes(turtle_obj, head_radius, center_y):
    """Animates the drawing of the robot's eyes."""
    eye_offset_x = head_radius * 0.42
    eye_offset_y = center_y + head_radius * 0.35
    eye_radius = head_radius * 0.12

    turtle_obj.pencolor(EYE_COLOR)
    turtle_obj.fillcolor(EYE_COLOR)

    # Left eye
    go_to(turtle_obj, -eye_offset_x, eye_offset_y - eye_radius)
    turtle_obj.setheading(0)
    turtle_obj.begin_fill()
    turtle_obj.circle(eye_radius)
    turtle_obj.end_fill()

    # Right eye
    go_to(turtle_obj, eye_offset_x, eye_offset_y - eye_radius)
    turtle_obj.setheading(0)
    turtle_obj.begin_fill()
    turtle_obj.circle(eye_radius)
    turtle_obj.end_fill()

    time.sleep(COMPONENT_PAUSE)

def draw_antennae(turtle_obj, head_radius, center_y):
    """Animates the drawing of the robot's antennae."""
    length = head_radius * 0.35
    thickness = head_radius * 0.08
    
    turtle_obj.pensize(thickness)
    turtle_obj.pencolor(ANDROID_GREEN)

    start_offset_x = head_radius * 0.52
    start_offset_y = center_y + head_radius * 0.78
    
    # Right antenna
    go_to(turtle_obj, start_offset_x, start_offset_y)
    turtle_obj.setheading(60) 
    turtle_obj.forward(length)

    # Left antenna
    go_to(turtle_obj, -start_offset_x, start_offset_y)
    turtle_obj.setheading(120) 
    turtle_obj.forward(length)

    time.sleep(COMPONENT_PAUSE)

def draw_animated_text(turtle_obj, center_y, head_radius):
    """Animates the drawing of the word 'android' letter by letter."""
    
    # Proportions based on the size of the logo above it
    R = head_radius * 0.15           # Base radius for circular parts of letters
    PEN_WIDTH = R * 0.45             # Thickness of the text lines
    START_Y = center_y - head_radius * 1.55 
    
    # Calculate starting X position so the word is centered
    # Total approximate width is ~16.5 * R based on letter widths + spacing
    current_x = - (16.5 * R) / 2 
    
    turtle_obj.pensize(PEN_WIDTH)
    turtle_obj.pencolor(TEXT_COLOR)

    # Helper function to move to the next letter
    def advance(spacing_multiplier):
        nonlocal current_x
        current_x += spacing_multiplier * R

    # --- Draw 'a' ---
    go_to(turtle_obj, current_x + R, START_Y)
    turtle_obj.setheading(0)
    turtle_obj.circle(R) # Circle part
    go_to(turtle_obj, current_x + 2*R, START_Y + 2.2*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(2.2*R) # Stem
    advance(2.8)

    # --- Draw 'n' ---
    go_to(turtle_obj, current_x, START_Y + 2.2*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(2.2*R) # Left stem
    go_to(turtle_obj, current_x, START_Y + 1.1*R)
    turtle_obj.setheading(90)
    turtle_obj.circle(-R, 180) # Arch
    turtle_obj.forward(1.1*R)  # Right stem
    advance(2.8)

    # --- Draw 'd' ---
    go_to(turtle_obj, current_x + R, START_Y)
    turtle_obj.setheading(0)
    turtle_obj.circle(R) # Circle part
    go_to(turtle_obj, current_x + 2*R, START_Y + 3.5*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(3.5*R) # Tall right stem
    advance(2.8)

    # --- Draw 'r' ---
    go_to(turtle_obj, current_x, START_Y + 2.2*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(2.2*R) # Stem
    go_to(turtle_obj, current_x, START_Y + 1.1*R)
    turtle_obj.setheading(90)
    turtle_obj.circle(-R, 80) # Short arch
    advance(2.0)

    # --- Draw 'o' ---
    go_to(turtle_obj, current_x + R, START_Y)
    turtle_obj.setheading(0)
    turtle_obj.circle(R) # Pure circle
    advance(2.8)

    # --- Draw 'i' ---
    go_to(turtle_obj, current_x, START_Y + 2.2*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(2.2*R) # Stem
    go_to(turtle_obj, current_x, START_Y + 3.2*R)
    turtle_obj.dot(PEN_WIDTH * 1.5) # Dot on top
    advance(1.5)

    # --- Draw 'd' ---
    go_to(turtle_obj, current_x + R, START_Y)
    turtle_obj.setheading(0)
    turtle_obj.circle(R) # Circle part
    go_to(turtle_obj, current_x + 2*R, START_Y + 3.5*R)
    turtle_obj.setheading(270)
    turtle_obj.forward(3.5*R) # Tall right stem

    time.sleep(COMPONENT_PAUSE)

# --- Main Program Execution ---

if __name__ == "__main__":
    screen = setup_screen()
    
    t = turtle.Turtle()
    t.speed(DRAWING_SPEED)
    t.shape("turtle") # Visually shows the turtle drawing
    
    HEAD_RADIUS = 180
    LOGO_VERTICAL_CENTER = 60 # Shifts the drawing up to make room for text
    
    t.clear()
    
    # Execute step-by-step drawing
    draw_android_head(t, HEAD_RADIUS, LOGO_VERTICAL_CENTER)
    draw_eyes(t, HEAD_RADIUS, LOGO_VERTICAL_CENTER)
    draw_antennae(t, HEAD_RADIUS, LOGO_VERTICAL_CENTER)
    draw_animated_text(t, LOGO_VERTICAL_CENTER, HEAD_RADIUS)

    # Hide the turtle when finished and wait for user to close
    t.hideturtle()
    screen.exitonclick()
