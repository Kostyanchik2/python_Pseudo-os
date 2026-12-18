import os
import sys
import notepad
import text
dirs = [
    "C:/System"
]
dirs_old = [
    dirs
]
files = [
    "C:/kernel.sys"
]
files_old = [
    files
]
def ru():
    global dirs
    global dirs_old
    global files
    global files_old
    cmd = input("C:/:")
    if cmd == "mkdir":
        d = input("Название папки: ")
        if d == "":
            print("ti ho?")
            return
        dirs.append(d)
        dirs_old = dirs
    if cmd == "ls":
        print(dirs)
        print(files)
    if cmd == "notepad":
        notepad.notepad(files)
        text_local = notepad.text
        files_old = [files]
while True:
    ru()

            
                    
                

