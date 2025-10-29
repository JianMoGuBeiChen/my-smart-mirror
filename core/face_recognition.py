import cv2, face_recognition, os, time

KNOWN_FACES_DIR = os.path.join(os.path.dirname(__file__), "known_faces")
os.makedirs(KNOWN_FACES_DIR, exist_ok=True)

def load_known_faces():
    faces, names = [], []
    for file in os.listdir(KNOWN_FACES_DIR):
        if file.lower().endswith((".jpg", ".png")):
            path = os.path.join(KNOWN_FACES_DIR, file)
            img = face_recognition.load_image_file(path)
            encs = face_recognition.face_encodings(img)
            if encs:
                faces.append(encs[0])
                names.append(os.path.splitext(file)[0])
    return faces, names

def detect_user(known_faces, known_names):
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()
    if not ret: return None
    rgb = frame[:, :, ::-1]
    locs = face_recognition.face_locations(rgb)
    encs = face_recognition.face_encodings(rgb, locs)
    for e in encs:
        matches = face_recognition.compare_faces(known_faces, e)
        if True in matches:
            return known_names[matches.index(True)]
    return None

def continuous_recognition(last_user, timeout=120):
    faces, names = load_known_faces()
    last_seen = time.time()
    while True:
        name = detect_user(faces, names)
        if name: last_seen, last_user = time.time(), name
        elif time.time() - last_seen > timeout:
            return None
        time.sleep(5)
