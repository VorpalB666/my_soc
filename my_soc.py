#Übergeordnete Datei, die alle anderen startet, alle Monitore, den logger, die Alarme etc.

import argparse
import file_monitor
import network_monitor
import process_monitor

def main():
    parser = argparse.ArgumentParser(description="monitor cpu for suspicous activities")
    parser.add_argument("-a", "--all", action="store_true", help="starts all monitors")
    parser.add_argument("-f", "--file", type=str, help="starts file-monitor for selected path")      # option that takes a value
    parser.add_argument("-n", "--network", action="store_true", help="starts network-monitor")
    parser.add_argument("-p", "--process", action="store_true", help="starts process-monitor full check")
    parser.add_argument("-s", "--proc_select", action="store_true", help="starts process-monitor check select")

    args = parser.parse_args()
    
    if args.all == True:
        print("all")
        path = (r"C:\Windows")
        file_monitor.file_monitor(path)
        network_monitor.network_monitor()
        process_monitor.full_check()
    elif args.file:
        print("file")
        path = args.file
        file_monitor.file_monitor(path)
    elif args.network == True:
        print("network")
        network_monitor.network_monitor()
    elif args.process == True:
        print("process")
        process_monitor.full_check() #Funktion in Modul muss genau bestimmt werden
    elif args.proc_select == True:
        print("proc_select")
        process_monitor.check_choice()
    else:
        print("no")

if __name__ == "__main__":
    main()

# richte es so ein, dass die Funktionen in den Modulen gezielt angesteuer werden können