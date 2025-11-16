import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from logger import logfile

class File_Handler(FileSystemEventHandler):
    def on_created(self, event):
        logfile(event)
        return super().on_created(event)
    def on_modified(self, event):
        logfile(event)
        return super().on_modified(event)
    def on_moved(self, event):
        logfile(event)
        return super().on_moved(event)
    def on_deleted(self, event):
        logfile(event)
        return super().on_deleted(event)
    def on_opened(self, event):
        logfile(event)
        return super().on_opened(event)
    def on_closed(self, event):
        logfile(event)
        return super().on_closed(event)

def file_monitor(path):
    print(path)
    event_handler = File_Handler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()


#Das Modul file_monitor.py soll in Echtzeit überwachen, ob sich im Dateisystem etwas verändert – z. B.:

#Wird eine neue Datei erstellt?
#Wird eine Datei gelöscht?
#Wird eine Datei verändert?
#Wird eine Datei verschoben?

#Diese Ereignisse sind typisch für Malware-Aktivitäten, z. B.:

#Ein Trojaner legt eine .exe im Autostart-Ordner ab
#Ein Virus verändert Systemdateien
#Ransomware verschlüsselt Dateien und benennt sie um


#1. Ein bestimmtes Verzeichnis überwachen
#Du gibst z. B. an: C:\Users\Stefan\Downloads oder /home/stefan/testordner
#2. Datei-Ereignisse erkennen
#Das Modul erkennt automatisch:

#Erstellen neuer Dateien
#Löschen von Dateien
#Ändern von Dateien (z. B. Inhalt oder Metadaten)
#Verschieben/Umbenennen von Dateien

#3. Ereignisse protokollieren
#Alle erkannten Ereignisse werden mit Zeitstempel und Pfad an dein logger.py weitergegeben, z. B.:
