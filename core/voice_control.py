import speech_recognition as sr, pyttsx3
from core.data_manager import add_task, get_tasks
from core.widgets import get_news

engine=pyttsx3.init(); engine.setProperty("rate",150)
def speak(t): print("Mirror:",t); engine.say(t); engine.runAndWait()

def listen():
    r=sr.Recognizer()
    with sr.Microphone() as s: audio=r.listen(s,phrase_time_limit=5)
    try: return r.recognize_google(audio).lower()
    except: return ""

def handle(cmd,user):
    if "add task" in cmd:
        t=cmd.replace("add task","").strip()
        if t: add_task(user,t); speak(f"Added {t}")
    elif "show news" in cmd:
        [speak(n) for n in get_news()]
    elif "show tasks" in cmd:
        ts=get_tasks(user)
        if not ts: speak("No tasks"); return
        for t in ts: speak(f"{t['task']} {'done' if t['done'] else 'pending'}")
    elif "stop" in cmd: speak("Goodbye"); return False
    else: speak("Didn't catch that")
    return True

def run_voice_assistant(user="Guest"):
    while True:
        cmd=listen()
        if "hey mirror" in cmd:
            speak("Yes?")
            if not handle(listen(),user): break
