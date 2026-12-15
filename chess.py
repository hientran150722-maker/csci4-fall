cols, rows = 8, 8
grid = [[col for col in range (cols)] for row in range (rows)]
def move_right (a: int,b: int):
    if a + 1 < cols + 1:
        return a + 1, b
    else:
        return a, b     

def move_left (a: int,b: int):
    if a - 1 > 0:
        return a - 1, b
    else:
        return a, b 

def move_forward (a: int,b: int):
    if b + 1 < rows + 1:
        return a, b + 1
    else:
        return a, b 

def move_backward (a: int,b: int):
    if b - 1 > 0:
        return a, b - 1
    else:
        return a, b 

def move_forward_right (a: int,b: int):
    if a + 1 < cols + 1 and b +1 < rows + 1:
        return a + 1, b +1
    else:
        return a, b 

def move_forward_left (a: int,b: int):
    if a - 1 > 0 and b + 1 < rows + 1:
        return a - 1, b + 1
    else:
        return a, b 

def move_backward_left (a: int,b: int):
    if a - 1 > 0 and b - 1 > 0:
        return a - 1, b - 1
    else:
        return a, b 

def move_backward_right (a: int,b: int):
    if a + 1 < cols + 1 and b - 1 > 0:
        return a + 1, b - 1
    else:
        return a, b 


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
a, b = 2, 3
for i in moves.values():
    print(i(a, b))
