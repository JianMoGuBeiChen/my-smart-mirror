import os,time,threading
from core.widgets import get_date_time,get_calendar,get_news
from core.weather import get_weather
from core.data_manager import get_tasks,add_task,toggle_task
from core.face_recognition import load_known_faces,detect_user,continuous_recognition
from core.voice_control import run_voice_assistant
from core.motion_sensor import start_motion_monitor,is_motion_detected

def clear(): os.system("clear" if os.name=="posix" else "cls")

def display_cli():
    start_motion_monitor()
    faces,names=load_known_faces()
    user=None
    while True:
        clear()
        d,t=get_date_time()
        print(f"\n🪞 SMART MIRROR (CLI)\n{'='*50}\n{d} | {t}\n🌦️ {get_weather()}\n")
        print("📰 News:"); [print(" -",n) for n in get_news()]
        print("\n📅 Calendar:\n",get_calendar())

        if not user:
            print("\n🔒 LOCKED — move or look at camera...")
            if is_motion_detected():
                u=detect_user(faces,names)
                if u:
                    user=u; print(f"\nWelcome {u}!\n")
                    threading.Thread(target=auto_lock_timer,args=(u,),daemon=True).start()
            time.sleep(3); continue

        print("🧾 To-Do List:")
        for i,t in enumerate(get_tasks(user)):
            s="[x]" if t["done"] else "[ ]"; print(f"{i+1}. {s} {t['task']}")

        cmd=input("\n> add <task> | toggle <#> | voice | logout | quit: ").strip()
        if cmd.startswith("add "): add_task(user,cmd[4:])
        elif cmd.startswith("toggle "):
            try: toggle_task(user,int(cmd.split()[1])-1)
            except: pass
        elif cmd=="voice": run_voice_assistant(user)
        elif cmd=="logout": user=None
        elif cmd=="quit": break

def auto_lock_timer(u):
    if continuous_recognition(u,timeout=120) is None:
        print("\nAuto-locked.\n")
