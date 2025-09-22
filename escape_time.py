# Average time to escape from a box

import random 
import time 

def escape_box(box):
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
        # path visualization  
        path.append(curr) 
        print_path(box, path) 
        time.sleep(0.2)  
        if curr in box: 
            return escape_time 

# -----
# | . |
# |   |
# -----

import sys 
if len(sys.argv) < 3:
    print("usage: python3 escape_time.py <width> <length>") 
    sys.exit(1) 
box_half_width = int(sys.argv[1])  
box_half_length = int(sys.argv[2]) 

box = set(
    [(box_half_width, y) for y in range(-box_half_length, box_half_length+1)] + 
    [(-box_half_width, y) for y in range(-box_half_length, box_half_length+1)] +
    [(x, box_half_length) for x in range(-box_half_width, box_half_width+1)] + 
    [(x, -box_half_length) for x in range(-box_half_width, box_half_width+1)] 
    ) 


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

# run trials and print mean escape time 

print_bounding_box(box) 
TRIALS = 1

mean_escape_time = sum([escape_box(box) for _ in range(TRIALS)])/TRIALS 
print(f"mean escape time: {mean_escape_time:.3f}")

