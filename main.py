import pygame as pg
import sys
import os
import zipfile
from sys import argv


width, height = 640, 480
sys.tracebacklimit = 0


def read_args():
    try:
        arg1 = sys.argv[1] # -p -path
    except IndexError: 
        raise Exception("no arguments\ntry adding -p | -path")

    match arg1:
        case "-p" | "-path":
            print("argument", arg1, "exists")
            return True
        case _:
            raise Exception("unrecognised argument")


def validate_osz():
    print("validating path")
    try:
        arg2 = sys.argv[2] # path
    except IndexError:
        raise Exception("path not provided")
       

    if os.path.exists(arg2):
        file_ext = arg2[len(arg2)-3:]
        print("path exists:", arg2)
        print("file ext:", file_ext)
        return arg2
    else:
        raise Exception(f"path '{arg2}' does not exist")


def extract_data_from_file(path):

    with zipfile.ZipFile(path, 'r') as archive:
        archive.printdir()
    # read difficulties which are .osu files from opened zip 
    # read necessary data like:
    # Hit objects <-- x,y,time,type,hitsound,objectParams,hitSample
    
    return 0


def get_key_difficulty():
    # 4k, 5k, 6k
    return 4 


def main():
    screen = pg.display.set_mode((width, height))
    
    read_args()
    file_path = validate_osz()
    extract_data_from_file(file_path)
    #get_key_difficulty()


    # row = x / (playfield / 4k|5k|6k) 
    # row = 1 / (width / get_key_difficulty(osu_map_path())) 

    r = pg.Rect(50, 50, 150, 50) # left, top, width, height

    while True:
        screen.fill((0, 0, 0)) # color
        pg.draw.rect(screen, (255, 255, 255), r) # display, color, rect
        pg.display.flip() # update the full display Surface to the screen


if __name__ == "__main__":
    pg.init()
    main()

