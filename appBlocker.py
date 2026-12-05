
import psutil
import datetime as dt
import os


bannedList = {"Notepad.exe"}

def find_procs_by_name(name):

    "Return a list of processes matching 'name'."
    
    ls = []
    for p in psutil.process_iter(["name", "exe", "cmdline"]):
        if name == p.info['name'] or \
                p.info['exe'] and os.path.basename(p.info['exe']) == name or \
                p.info['cmdline'] and p.info['cmdline'][0] == name:
            ls.append(p)
    return ls


time = dt.datetime.now()
day = time.weekday()
hour = time.hour

is_allowed = False
"""
if (day == 5):
    if 15<= hour <= 23:
        is_allowed = True
    else:
        is_allowed = False
elif (day == 6):
    is_allowed = True
else:
    is_allowed = False
"""

if is_allowed != True:
    for element in bannedList:

        procs = find_procs_by_name(element)

        for p in procs:
            p.terminate()

        gone, alive = psutil.wait_procs(procs, timeout=3)

        for p in alive:
            p.kill()

