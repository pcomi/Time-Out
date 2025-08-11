import psutil
import time
import tkinter
import playsound
import threading
import os

PROCESS_NAME = "javaw.exe" #minecraft for this example, from task manager
ALARM_SOUND = "alarm.mp3" #path to sound file for the alarm to play when time runs out
TIMER = 9000 #2.5 hours of usage
GRACE = 600 #10 extra minutes to let you finish up the session

def play_alarm():
    playsound.playsound(ALARM_SOUND)

def grace_period():
    grace = GRACE
    while(grace):
        grace -= 1
        time.sleep(1)
        if grace == 0:
            process.kill()
            print("killed process")
            os._exit(0)

for process in psutil.process_iter():
    if process.name() == PROCESS_NAME:
        timer = TIMER
        while(timer):
            timer -= 1
            time.sleep(1)

        threading.Thread(target=play_alarm, daemon=True).start() #different thread for sound
        threading.Thread(target=grace_period, daemon=True).start()

        window = tkinter.Tk()
        window.geometry("400x200")
        window.title("Get Off")
        window.protocol("WM_DELETE_WINDOW", window.withdraw) #close the popup but not the whole program
        label = tkinter.Label(window, text="TIME IS UP!", fg="red")
        label.pack()
        window.mainloop()