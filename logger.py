'''
dient der Protokollierung von Informationen, Warnungen und Fehlern
verwende logging (https://docs.python.org/3/library/logging.html)
Funktionen:
- setup_logger() initialisiert das Logging-System (z. B. Log-Datei, Format, Level)
- log_info(message) protokolliert eine normale Information
- log_warning(message) protokolliert eine Warnung
- log_error(message) protokolliert einen Fehler
- get_log_file() Gibt den Pfad zur aktuellen Log-Datei zurück (optional)
'''

import logging
import sys

def logfile(event):
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s",
                        datefmt='%Y-%m-%d %H:%M:%S')
    handle_file = (logging.FileHandler("logdata.log"))
    handle_console = (logging.StreamHandler(sys.stdout))

    handle_file.setFormatter(formatter)
    handle_console.setFormatter(formatter)
    logger.addHandler(handle_file)
    logger.addHandler(handle_console)
    
    #print(event)
    event_type = (f"{event}").split(",")
    #print(event_type[2])
    
    #print(event_type[1])
    #print(event_type[0])
    #print(event_type)
    
    if len(event_type) > 2:
        if event_type[2] == " event_type='opened'":
            logger.debug(f"{event}")
        elif event_type[2] == " event_type='closed'":
            logger.debug(f"{event}")
        elif event_type[2] == " event_type='modified'":
            logger.info(f"{event}")
        elif event_type[2] == " event_type='moved'":
            logger.warning(f"{event}")
        elif event_type[2] == " event_type='deleted'":
            logger.warning(f"{event}")
        elif event_type[2] == " event_type='created'":
            logger.warning(f"{event}")
    else:
        pass
    
    if len(event_type) > 0:
        if event_type[1] == " Net-use":
            logger.warning(f"{event}")
        elif event_type[1] == " Package traffic":
            logger.warning(f"{event}")
        elif event_type[0] == "Usage-Info":
            logger.info(f"{event}")
        elif event_type[0] == "Suspicous_Name":
            logger.warning(f"{event}")
        elif event_type[0] == "Process-Info":
            logger.info(f"{event}")
        elif event_type[0] == "High-Usage":
            logger.info(f"{event}")
        elif event_type[0] == "Very-High-Usage":
            logger.warning(f"{event}")
    elif len(event_type) > 2:
        print("long")
    else:
        logger.error("No ASCII stuff")
        #logger.critical("Oh my God!")
    
    logger.handlers.clear()

        # Events werden mehrfach dokumentiert - wie verhindern?  --> Logger "leeren"?

#https://docs.python.org/3/howto/logging.html#logging-basic-tutorial
#https://www.delftstack.com/howto/python/python-logging-to-file-and-console/
