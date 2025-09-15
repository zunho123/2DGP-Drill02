from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

while True:
    x1 = 400
    while (x1 < 780):
     clear_canvas_now()
     grass.draw_now(400, 30)
     character.draw_now(x1, 90)
     x1 = x1 + 2
     delay(0.01)

    y1 = 90
    while (y1 < 570):
     clear_canvas_now()
     grass.draw_now(400, 30)
     character.draw_now(780, y1)
     y1 = y1 + 2
     delay(0.01)

    x2 = 780
    while (x2 > 20):
     clear_canvas_now()
     grass.draw_now(400, 30)
     character.draw_now(x2, 570)
     x2 = x2 - 2
     delay(0.01)

    y2 = 570
    while (y2 > 90):
     clear_canvas_now()
     grass.draw_now(400, 30)
     character.draw_now(20, y2)
     y2 = y2 - 2
     delay(0.01)

    x3 = 20
    while (x3 < 400):
     clear_canvas_now()
     grass.draw_now(400, 30)
     character.draw_now(x3, 90)
     x3 = x3 + 2
     delay(0.01)

    r = 250
    cx = 400
    cy = 90 + r
    for deg in range (270, 270 - 360, -2):
        clear_canvas_now()
        grass.draw_now(400, 30)
        rad = math.radians(deg)
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        character.draw_now(x, y)
        delay(0.01)
