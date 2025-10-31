import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import json


def load_data():
    with open("data/schedule.json", encoding="utf-8") as f:
        schedule = json.load(f)
    with open("data/grades.json", encoding="utf-8") as f:
        grades = json.load(f)
    with open("data/resources.json", encoding="utf-8") as f:
        resources = json.load(f)
    return schedule, grades, resources


schedule, grades, resources = load_data()

pygame.init()
display = (1000, 700)
screen = pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("VR Testing SUEP Prototype")

gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
glTranslatef(0.0, -1.5, -20)
glEnable(GL_DEPTH_TEST)

cube_vertices = [
    (-0.5, -0.5, -0.5),
    (0.5, -0.5, -0.5),
    (0.5, 0.5, -0.5),
    (-0.5, 0.5, -0.5),
    (-0.5, -0.5, 0.5),
    (0.5, -0.5, 0.5),
    (0.5, 0.5, 0.5),
    (-0.5, 0.5, 0.5),
]

cube_surfaces = ((0, 1, 2, 3), (3, 2, 6, 7), (7, 6, 5, 4), (4, 5, 1, 0), (1, 5, 6, 2), (4, 0, 3, 7))

cube_colors = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]


def draw_cube(x, y, z):
    glPushMatrix()
    glTranslatef(x, y, z)
    glRotatef(pygame.time.get_ticks() * 0.02 % 360, 1, 1, 0)
    glBegin(GL_QUADS)
    for i, surface in enumerate(cube_surfaces):
        glColor3fv(cube_colors[i])
        for vertex in surface:
            glVertex3fv(cube_vertices[vertex])
    glEnd()
    glPopMatrix()


current_scenario = "schedule"
scenarios = ["schedule", "grades", "resources"]


def switch_scenario(key):
    global current_scenario
    if key == K_1:
        current_scenario = "schedule"
    elif key == K_2:
        current_scenario = "grades"
    elif key == K_3:
        current_scenario = "resources"


def handle_click(x, y):
    print(f"Clicked at: {x}, {y}")
    if current_scenario == "grades":
        grades[0]["grade"] = (grades[0]["grade"] % 5) + 1
        print(f"Updated grade: {grades[0]}")
    elif current_scenario == "resources":
        resources[0]["available"] = not resources[0]["available"]
        print(f"Resource status changed: {resources[0]}")


running = True
while running:
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == KEYDOWN:
            switch_scenario(event.key)
        if event.type == MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            handle_click(mouse_x, mouse_y)

    if current_scenario == "schedule":
        for i, _ in enumerate(schedule):
            draw_cube(-4 + i * 3, 2, 0)
    elif current_scenario == "grades":
        for i, _ in enumerate(grades):
            draw_cube(-4 + i * 3, 0, 0)
    elif current_scenario == "resources":
        for i, item in enumerate(resources):
            draw_cube(-4 + i * 3, -2, 0)

    pygame.display.flip()
    pygame.time.wait(20)

pygame.quit()
