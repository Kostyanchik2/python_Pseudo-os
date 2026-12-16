import os
import sys
dirs = [
    "C:/System"
]
dirs_old = [
    dirs
]
def ru():
    global dirs
    global dirs_old
    cmd = input("C:/:")
    if cmd == "mkdir":
        d = input("Название папки")
        if d == "":
            print("ti ho?")
            return
        dirs = dirs_old + [d]
        dirs_old = dirs
    if cmd == "ls":
        print(dirs)
while True:
    ru()
