
import psutil
import datetime as dt
import os
import time
import tomllib
from pathlib import Path

parent = Path(__file__).parent
with open(parent / "appBlockerConfig.toml", "rb") as f:
    data = tomllib.load(f)


bannedList = data["bannedList"] 
schedule = data["schedule"]



def find_procs_by_name(name):

    "Return a list of processes matching 'name'."
    
    ls = []
    for p in psutil.process_iter(["name","exe"]):
        if name == p.info['name'] or \
                p.info['exe'] and os.path.basename(p.info['exe']) == name:
            ls.append(p)
    return ls


while True:
    try:
        currentTime = dt.datetime.now()
        day = currentTime.weekday()
        hour = currentTime.hour


        
        if (schedule[0][day] == 1) and (schedule[1][day] <= hour <= schedule[2][day]):
            is_allowed = True
        else:
            is_allowed = False


        if not is_allowed:
            for element in bannedList:
                try:
                    procs = find_procs_by_name(element)

                    for p in procs:
                        p.terminate()

                    gone, alive = psutil.wait_procs(procs, timeout=3)

                    for p in alive:
                        p.kill()
                except psutil.NoSuchProcess:
                    pass
                except psutil.AccessDenied:
                    pass
        time.sleep(15)
    except KeyboardInterrupt:
        print("exiting")
        exit()


