import json, os
DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def load_all():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f: json.dump({}, f)
    with open(DATA_FILE) as f: return json.load(f)

def save_all(d): open(DATA_FILE, "w").write(json.dumps(d, indent=2))

def get_user(u):
    d = load_all()
    if u not in d: d[u] = {"todos":[]}; save_all(d)
    return d[u]

def add_task(u, t):
    d = get_user(u); 
    if len(d["todos"])<10:
        d["todos"].append({"task":t,"done":False}); save_user(u,d)

def toggle_task(u,i):
    d=get_user(u)
    if 0<=i<len(d["todos"]): d["todos"][i]["done"]=not d["todos"][i]["done"]; save_user(u,d)

def save_user(u,ud): d=load_all(); d[u]=ud; save_all(d)
def get_tasks(u): return get_user(u)["todos"]
