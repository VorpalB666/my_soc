'''
process_monitor.py
├── get_running_processes()      # Holt alle aktuellen Prozesse
├── detect_new_processes()       # Erkennt neue Prozesse seit letztem Check
├── analyze_process(proc)        # Prüft, ob verdächtig (z. B. hoher CPU-Verbrauch)
├── log_process_event(proc)      # Übergibt an logger.py
├── start_process_monitor()      # Startet die Überwachung in einer Schleife

Das Modul soll:

Alle laufenden Prozesse auflisten
Neue Prozesse erkennen (z. B. wenn Malware gestartet wird)
Ressourcenverbrauch überwachen (CPU, RAM)
Zugehörige Dateien und Pfade prüfen
Ereignisse an logger.py weitergeben

Bibliothek      Zweck
psutil          Prozesse und Systemressourcen überwachen
os              Pfade und Dateinamen prüfen
time            Für regelmäßige Überprüfung
logger.py       Für Logging
 
 Was solltest du überwachen?
Prozessname (z. B. malware.exe)
PID (Prozess-ID)
Pfad zur ausführbaren Datei
CPU- und RAM-Nutzung
Startzeit
Optional: Netzwerkaktivität des Prozesses
'''

import psutil
from logger import logfile

#CPU-usage in percent
def cpu_usage():
    cpu_percent = psutil.cpu_percent(interval=1)
    print(f"Current cpu-usage: {cpu_percent} %")
    event = (f"Usage-Info, Current cpu-usage: {cpu_percent} %")
    logfile(event)

#show running processes with high memory usage, warning if cpu-percent of process is high (>5%)
def all_processes():
    print("The following processes are currently running:")
    n = 1
    for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_percent']):
        event = (f"Process-Info, Process {n}: {proc.info}")
        logfile(event)
        n += 1

    psutil.process_iter.cache_clear()
    
def check_usage():
    print("These processes need a high amount of ressources:")
    for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_percent']):
        processes = proc.info
        memory = processes.get('memory_percent') #get data from dictionary
        if memory > 1:
            cpu_percent = psutil.cpu_percent(interval=1)
            processes.update({'cpu_percent':cpu_percent})
            if cpu_percent > 10:
                event = (f"Very-High-Usage, {processes}")
                logfile(event)
            elif 10 > cpu_percent > 1:
                event = (f"High-Usage, {processes}")
                logfile(event)
            else:
                pass
        else:
            pass
        
    psutil.process_iter.cache_clear()

def check_name():
    print("These processes have a noticeable name:")
    for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_percent']):
        processes = proc.info
        name = processes.get('name').split(".")
        if name[-1] != "exe":
            event = (f"Suspicous_Name, {name}")
            logfile(event)
        else:
            pass

    psutil.process_iter.cache_clear()

def full_check():
    cpu_usage()
    all_processes()
    check_usage()
    check_name()

def check_choice():
    choice = input("Options:\n"
        "U = CPU-Usage\n"
        "A = All processes\n"
        "R = Usage per process\n"
        "N = Processes by name\n"
        "F = Full Check\n"
        "What do you want to check?\n")
    if choice == "U":
        cpu_usage()
    elif choice == "A":
        all_processes()
    elif choice == "R":
        check_usage()
    elif choice == "N":
        check_name()
    elif choice == "F":
        full_check()
    else:
        print("Wrong input")
