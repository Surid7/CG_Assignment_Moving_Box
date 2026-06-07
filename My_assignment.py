from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import os

#Global variables for box position
box_x = 0.0
box_y = 0.0


#Draw function: called every frame
def draw():
    glClear(GL_COLOR_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glTranslatef(box_x, box_y, 0)  # 2D transformation (pan)

    # Draw red square(Shape Drawing + Color Fill)
    glColor3f(1, 0, 0)
    glBegin(GL_QUADS)
    glVertex2f(-40, -40)
    glVertex2f(40, -40)
    glVertex2f(40, 40)
    glVertex2f(-40, 40)
    glEnd()

    # Draw green line (Line Drawing + Clipping test)
    glColor3f(0, 1, 0)
    glBegin(GL_LINES)
    glVertex2f(-300, 0)
    glVertex2f(300, 0)
    glEnd()

    glutSwapBuffers()


#Reshape function: sets projection when window resizes
def reshape(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-w / 2, w / 2, -h / 2, h / 2)  # 2D orthographic projection
    glMatrixMode(GL_MODELVIEW)


#Special keyboard handler: arrow keys
def keyboard_special(key, x, y):
    global box_x, box_y
    if key == GLUT_KEY_UP:
        box_y += 10
    elif key == GLUT_KEY_DOWN:
        box_y -= 10
    elif key == GLUT_KEY_LEFT:
        box_x -= 10
    elif key == GLUT_KEY_RIGHT:
        box_x += 10
    glutPostRedisplay()


#ASCII keyboard handler: WASD and ESC
def keyboard_ascii(key, x, y):
    global box_x, box_y
    if key == b'\x1b':  # ESC
        os._exit(0)
    elif key == b'w':
        box_y += 10
    elif key == b's':
        box_y -= 10
    elif key == b'a':
        box_x -= 10
    elif key == b'd':
        box_x += 10
    glutPostRedisplay()


#Main GLUT setup
glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(800, 600)
glutCreateWindow(b"Moving Box - Fixed")
glClearColor(0.2, 0.2, 0.3, 1.0)

glutDisplayFunc(draw)
glutReshapeFunc(reshape)
glutSpecialFunc(keyboard_special)
glutKeyboardFunc(keyboard_ascii)

glutMainLoop()