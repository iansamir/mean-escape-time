# Average time to escape from a box

import random 
import time 
import os 

def escape_box(box, print_path=False):
    escape_time = 0 
    start = [0, 0] 
    moves = [[0, 1], [1, 0], [-1, 0], [0, -1]] 

    curr_x, curr_y = start
    path = [] 

    while True: 
        move_x, move_y = moves[random.randrange(4)]  
        curr_x += move_x 
        curr_y += move_y
        escape_time += 1
        curr = (curr_x, curr_y)
        if print_path:
            path.append(curr) 
            print_path(box, path) 
            time.sleep(0.05)  
        if curr in box: 
            return escape_time 

def draw_box(m, n):
    box = set(
        [( m, y) for y in range(-n, n+1)] +   # right side
        [(-m, y) for y in range(-n, n+1)] +   # left side
        [(x,  n) for x in range(-m, m+1)] +   # top
        [(x, -n) for x in range(-m, m+1)]     # bottom
    )
    return box

def print_bounding_box(box): 
    print("bounding box:") 
    for y in range(-box_half_length, box_half_length + 1):
        row = "" 
        for x in range(-box_half_width, box_half_width + 1):
            if (x, y) in box: 
                row += "." 
            else: 
                row += " " 
        
        print(row) 

def print_path(box, path):
    os.system("clear") 
    for y in range(-box_half_length, box_half_length + 1):
        row = "" 
        for x in range(-box_half_width, box_half_width + 1):
            if (x, y) in box: 
                row += "." 
            elif (x, y) in path:
                row += "$"
            else: 
                row += " " 
        
        print(row) 



if __name__ == "__main__":
    # -----
    # | . |
    # |   |
    # -----

    import sys 
    if len(sys.argv) < 3:
        print("usage: python3 escape_time.py <m> <n> draws (2m+1)x(2n+1) box") 
        sys.exit(1) 
    box_half_width = int(sys.argv[1])  
    box_half_length = int(sys.argv[2]) 

    # run trials and print mean escape time 

    box = draw_box(box_half_width, box_half_length) 
    print_bounding_box(box) 
    TRIALS = 5_000_000

    mean_escape_time = sum([escape_box(box) for _ in range(TRIALS)])/TRIALS 
    print(f"mean escape time: {mean_escape_time:.3f}")

