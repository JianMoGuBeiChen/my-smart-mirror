import tkinter as tk
from tkinter import ttk
import threading, time
from core.widgets import get_date_time,get_news,get_calendar
from core.weather import get_weather
from core.data_manager import get_tasks,toggle_task,add_task
from core.face_recognition import load_known_faces,detect_user,continuous_recognition
from core.voice_control import run_voice_assistant
from core.motion_sensor import start_motion_monitor,is_motion_detected

def run_gui():
    root=tk.Tk(); root.title("Smart Mirror"); root.configure(bg="black"); root.geometry("1024x600")

    time_lbl=tk.Label(root,fg="white",bg="black",font=("Arial",48))
    date_lbl=tk.Label(root,fg="white",bg="black",font=("Arial",20))
    weather_lbl=tk.Label(root,fg="white",bg="black",font=("Arial",18))
    news_lbl=tk.Label(root,fg="white",bg="black",justify="left",font=("Arial",14))
    cal_lbl=tk.Label(root,fg="white",bg="black",justify="left",font=("Courier",14))
    todo_frame=tk.Frame(root,bg="black")
    voice_btn=ttk.Button(root,text="🎙️ Voice",command=lambda:threading.Thread(target=run_voice_assistant,args=(user,),daemon=True).start())
    for w in [time_lbl,date_lbl,weather_lbl,news_lbl,cal_lbl,todo_frame,voice_btn]: w.pack(pady=5)

    known_faces,known_names=load_known_faces()
    user=None; start_motion_monitor()

    def update_static():
        while True:
            date,time_s=get_date_time()
            time_lbl.config(text=time_s); date_lbl.config(text=date)
            weather_lbl.config(text=get_weather())
            news_lbl.config(text="\n".join(["• "+n for n in get_news()]))
            cal_lbl.config(text=get_calendar())
            time.sleep(60)

    def update_todo(u):
        for w in todo_frame.winfo_children(): w.destroy()
        tk.Label(todo_frame,text=f"Welcome, {u}",fg="white",bg="black",font=("Arial",18)).pack()
        for i,t in enumerate(get_tasks(u)):
            var=tk.BooleanVar(value=t["done"])
            chk=ttk.Checkbutton(todo_frame,text=t["task"],variable=var,command=lambda i=i:toggle_task(u,i))
            chk.pack(anchor="w")
        ttk.Button(todo_frame,text="Add Task",command=lambda:add_task_popup(u)).pack(pady=5)

    def add_task_popup(u):
        p=tk.Toplevel(root); tk.Label(p,text="Task:").pack(); e=tk.Entry(p); e.pack()
        tk.Button(p,text="Save",command=lambda:(add_task(u,e.get()),p.destroy(),update_todo(u))).pack()

    def lock_screen():
        nonlocal user; user=None
        for w in todo_frame.winfo_children(): w.destroy()
        tk.Label(todo_frame,text="🔒 LOCKED\nLook at the mirror or move to unlock",
                 fg="gray",bg="black",font=("Arial",18)).pack()

    def monitor():
        nonlocal user
        lock_screen()
        while True:
            if not user and is_motion_detected():
                u=detect_user(known_faces,known_names)
                if u:
                    user=u; update_todo(u)
                    threading.Thread(target=auto_lock_timer,args=(u,),daemon=True).start()
            time.sleep(2)

    def auto_lock_timer(u):
        if continuous_recognition(u,timeout=120) is None:
            lock_screen()

    threading.Thread(target=update_static,daemon=True).start()
    threading.Thread(target=monitor,daemon=True).start()
    root.mainloop()
