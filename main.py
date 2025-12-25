import time
import csv
from pynput import *
import tkinter as tk
from tkinter import *
from tkinter import messagebox
#global variables

logging_active = False
start_time = None
key_count = 0
keys_logged=[]

#listers

def on_press(key):
    global key_count,keys_logged


    if logging_active:

        key_count +=1
        try:
            keys_logged.append(key.char)
        except AttributeError:
            keys_logged.append(str(key))

#starting loggings


def start_logging():
    global logging_active,start_time,key_count,keys_logged
    key_count = 0
    keys_logged=[]
    logging_active = True
    start_time = time.time()
    status_label.config(text="Status: Logging started !",fg="green")




#stop logging
def stop_logging():
    global logging_active,start_time
    logging_active = False
    end_time = time.time()

    duration=round(end_time-start_time,2)

    wpm=round((key_count/5)/(duration/60),2) if duration > 0 else 0
    save_to_csv(duration,wpm)
    messagebox.showinfo("Result",f"Total keys:{key_count}\nTime {duration}sec\nTyping Speed:{wpm} WPM")

    status_label.config(text="Status: logging Stopped",fg='red')

#csv part

def save_to_csv(duration,wpm):
    with open("keystroke_data.csv","a",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Total keys","Duration(sec)","Typing Speed (WPM)"])
        writer.writerow([key_count,duration,wpm])





#Graphics

root = tk.Tk()
root.title("Keystroke Dynamics Analyzer")
root.geometry("400x300")
consent=messagebox.askyesno("Consent Required !",
                            "This application records keystrokes ONLY inside this application.\nDo you agree ? ")

if not consent:
    root.destroy()
    exit()
title_label = tk.Label(root,text="Keystroke Dynamics Project",font=("Arial",14))
title_label.pack(pady=10)


status_label = tk.Label(root,text="Status:Idle",fg="blue")
status_label.pack(pady=5)

start_btn = tk.Button(root,text="Start Logging",width=20,command=start_logging)
start_btn.pack(pady=5)

stop_btn = tk.Button(root,text="Stop Logging",width=20,command=stop_logging)
stop_btn.pack(pady=5)


listener = keyboard.Listener(on_press=on_press)
listener.start()












#watermark

watermark_label=tk.Label(root,text="Developed By Bappi Singh",font=("Arial",9),fg="black")
watermark_label.pack(side="bottom",pady=5)


root.mainloop()

            
