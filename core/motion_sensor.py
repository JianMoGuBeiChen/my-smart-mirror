import RPi.GPIO as GPIO, time, threading

PIR_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

motion_detected=False
_last_motion=time.time()

def _monitor():
    global motion_detected,_last_motion
    while True:
        if GPIO.input(PIR_PIN):
            motion_detected=True
            _last_motion=time.time()
        else:
            if time.time()-_last_motion>5:
                motion_detected=False
        time.sleep(0.5)

def start_motion_monitor():
    t=threading.Thread(target=_monitor,daemon=True)
    t.start()

def is_motion_detected(): return motion_detected
