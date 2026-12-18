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
    cmd = input("C:/: ")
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
        files_old = [files]
    if cmd == "read":
        print(text.text_local)
    if cmd == "exit":
        sys.exit()
while True:
    ru()

            
                    
                

