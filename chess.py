cols, rows = 8, 8
grid = [[col for col in range (cols)] for row in range (rows)]
def move_right (a: int,b: int):
    if a + 1 < cols + 1:
        return a + 1, b
    else:
        None    

def move_left (a: int,b: int):
    if a - 1 > 0:
        return a - 1, b
    else:
        None

def move_forward (a: int,b: int):
    if b + 1 < rows + 1:
        return a, b + 1
    else:
        None 

def move_backward (a: int,b: int):
    if b - 1 > 0:
        return a, b - 1
    else:
        None

def move_forward_right (a: int,b: int):
    if a + 1 < cols + 1 and b +1 < rows + 1:
        return a + 1, b +1
    else:
        None

def move_forward_left (a: int,b: int):
    if a - 1 > 0 and b + 1 < rows + 1:
        return a - 1, b + 1
    else:
        None

def move_backward_left (a: int,b: int):
    if a - 1 > 0 and b - 1 > 0:
        return a - 1, b - 1
    else:
        None

def move_backward_right (a: int,b: int):
    if a + 1 < cols + 1 and b - 1 > 0:
        return a + 1, b - 1
    else:
        None


moves = {
    'right': move_right,
    'left': move_right,
    'forward': move_forward,
    'backward': move_backward,
    'ri_back': move_backward_right,
    'ri_for': move_forward_right,
    'le_back': move_backward_left,
    'le_for': move_forward_left
}

import random
a, b = 2, 3
visited = {(a,b)}
direction = list(moves)
random.shuffle(direction)
for i in direction:

#keep track of the king move, a and b is different to the previous a b
# choose a random movement in moves, keep choosing randomly but keep track which position have visited to not choose
