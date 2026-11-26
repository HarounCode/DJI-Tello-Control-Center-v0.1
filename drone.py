from djitellopy import Tello

tello = Tello()

connecte = False


def connecter():
    global connecte

    tello.connect()
    connecte = True


def decoller():
    tello.takeoff()


def atterir():
    tello.land()


def urgence():
    tello.emergency()


def avancer():
    tello.move_forward(20)


def reculer():
    tello.move_back(20)


def droite():
    tello.move_right(20)


def gauche():
    tello.move_left(20)


def monter():
    tello.move_up(20)


def descendre():
    tello.move_down(20)


def rotation_droite():
    tello.rotate_clockwise(20)


def rotation_gauche():
    tello.rotate_counter_clockwise(20)
