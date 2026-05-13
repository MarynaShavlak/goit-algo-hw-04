import turtle


def koch_curve(t, order, size):
    """Draw a single Koch curve segment recursively."""
    if order == 0:
        t.forward(size)
    else:
        koch_curve(t, order - 1, size / 3)
        t.left(60)
        koch_curve(t, order - 1, size / 3)
        t.right(120)
        koch_curve(t, order - 1, size / 3)
        t.left(60)
        koch_curve(t, order - 1, size / 3)


def draw_koch_snowflake(order, size=300):
    """Draw a Koch snowflake with the given recursion level."""
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()


if __name__ == "__main__":
    try:
        order = int(input("Enter recursion level (0-5): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
    else:
        if order < 0:
            print("Recursion level must be non-negative.")
        elif order > 5:
            print("Recursion level too high (max 5). It would take too long to draw.")
        else:
            draw_koch_snowflake(order)