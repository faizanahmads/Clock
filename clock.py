#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Mini Clock

A live analog clock made with Python turtle.
It shows the current time with hour, minute and second hands,
plus the weekday, date and digital time.

Run:
    python clock.py

No install needed. Only Python's built-in turtle and datetime modules.
"""

import datetime
import math
import turtle


# ---------------------------------------------------------------- helpers

def move(distance):
    """Move forward without drawing a line."""
    turtle.penup()
    turtle.forward(distance)
    turtle.pendown()


def create_hand(name, length):
    """Create a clock-hand shape and register it with turtle."""
    turtle.reset()
    move(-length * 0.12)
    turtle.begin_poly()
    turtle.forward(length * 1.12)
    turtle.end_poly()
    hand = turtle.get_poly()
    turtle.register_shape(name, hand)


def get_weekday(today):
    """Return the weekday name, for example 'Thursday'."""
    return ["Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"][today.weekday()]


def get_date(today):
    """Return the date, for example '2026-12-31'."""
    return "%s-%02d-%02d" % (today.year, today.month, today.day)


# ---------------------------------------------------------------- clock face

def create_clock(radius, face):
    """Draw the clock face once: circle, 60 ticks and numbers 1-12."""
    face.hideturtle()
    face.speed(0)
    face.penup()

    # outer circle, white face with a dark rim
    face.goto(0, -radius)
    face.pendown()
    face.pensize(6)
    face.pencolor("#1f2a37")
    face.fillcolor("white")
    face.begin_fill()
    face.circle(radius)
    face.end_fill()

    # thin inner ring
    face.penup()
    face.goto(0, -(radius - 14))
    face.pendown()
    face.pensize(2)
    face.pencolor("#cbd5e1")
    face.circle(radius - 14)
    face.penup()

    # 60 minute ticks; longer tick every 5 minutes
    for i in range(60):
        angle = math.radians(90 - i * 6)
        outer = radius - 22
        inner = radius - 46 if i % 5 == 0 else radius - 34
        face.goto(inner * math.cos(angle), inner * math.sin(angle))
        face.pendown()
        face.pensize(5 if i % 5 == 0 else 2)
        face.pencolor("#1f2a37" if i % 5 == 0 else "#94a3b8")
        face.goto(outer * math.cos(angle), outer * math.sin(angle))
        face.penup()

    # numbers 1 to 12
    face.pencolor("#1f2a37")
    for number in range(1, 13):
        angle = math.radians(90 - number * 30)
        x = (radius - 72) * math.cos(angle)
        y = (radius - 72) * math.sin(angle) - 13
        face.goto(x, y)
        face.write(str(number), align="center",
                   font=("Courier", 20, "bold"))


# ---------------------------------------------------------------- live tick

def start_tick(second_hand, minute_hand, hour_hand, printer):
    """Move the hands to the current time. Runs again every 200 ms."""
    today = datetime.datetime.today()
    second = today.second + today.microsecond * 1e-6
    minute = today.minute + second / 60
    hour = (today.hour + minute / 60) % 12

    # hand shapes point 90 degrees behind the turtle heading,
    # so add 90: 12 o'clock is heading 180, angles go clockwise
    second_hand.setheading(180 - 6 * second)
    minute_hand.setheading(180 - 6 * minute)
    hour_hand.setheading(180 - 30 * hour)

    # weekday, date and digital time (redraw only when the second changes,
    # so the text does not flicker)
    if getattr(printer, "_last_second", None) == today.second:
        turtle.ontimer(
            lambda: start_tick(second_hand, minute_hand, hour_hand, printer), 200)
        return
    printer._last_second = today.second
    turtle.tracer(False)
    printer.clear()
    printer.pencolor("#475569")
    printer.goto(0, 58)
    printer.write(get_weekday(today), align="center",
                  font=("Courier", 16, "bold"))
    printer.goto(0, -88)
    printer.write(get_date(today), align="center",
                  font=("Courier", 15, "bold"))
    printer.pencolor("#dc2626")
    printer.goto(0, -118)
    printer.write(today.strftime("%H:%M:%S"), align="center",
                  font=("Courier", 17, "bold"))
    turtle.tracer(True)

    turtle.ontimer(
        lambda: start_tick(second_hand, minute_hand, hour_hand, printer), 200)


# ---------------------------------------------------------------- start

def start():
    screen = turtle.Screen()
    screen.setup(width=640, height=720)
    screen.title("Python Mini Clock")
    screen.bgcolor("#eef2f7")
    turtle.tracer(False)

    # make the three hand shapes
    create_hand("second_hand", 168)
    create_hand("minute_hand", 148)
    create_hand("hour_hand", 104)

    turtle.hideturtle()   # hide the default turtle used to make hand shapes

    # draw the face
    face = turtle.Turtle()
    create_clock(215, face)

    # second, minute and hour hands
    second_hand = turtle.Turtle()
    second_hand.shape("second_hand")
    second_hand.color("#dc2626")

    minute_hand = turtle.Turtle()
    minute_hand.shape("minute_hand")
    minute_hand.color("#1f2a37")

    hour_hand = turtle.Turtle()
    hour_hand.shape("hour_hand")
    hour_hand.color("#1f2a37")

    for hand in (hour_hand, minute_hand, second_hand):
        hand.shapesize(1, 1, 3)
        hand.speed(0)
        hand.penup()

    # centre dot
    centre = turtle.Turtle()
    centre.hideturtle()
    centre.penup()
    centre.goto(0, 0)
    centre.dot(18, "#1f2a37")
    centre.dot(8, "#dc2626")

    # writer for weekday, date and digital time
    printer = turtle.Turtle()
    printer.hideturtle()
    printer.penup()
    printer.speed(0)

    turtle.tracer(True)
    start_tick(second_hand, minute_hand, hour_hand, printer)
    turtle.mainloop()


if __name__ == "__main__":
    start()
