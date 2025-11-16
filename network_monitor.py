#Bibliotheken  und Zweck 
# psutil Zeigt aktive Netzwerkverbindungen und zugehörige ProzessesocketFür DNS-Auflösung
# https://psutil.readthedocs.io/en/latest/
# socket für DNS-Auflösung, IP-Infos
# Scapy (optional) für tiefergehende Paketanalyse (Sniffing, Protokolle)
# logger.py

import psutil
import time
from logger import logfile

def wlan_usage(inf = "WLAN"):
    net_stat = psutil.net_io_counters(pernic=True, nowrap=True)[inf]

    net_in_1 = net_stat.bytes_recv
    net_out_1 = net_stat.bytes_sent

    pack_in_1 = net_stat.packets_recv
    pack_out_1 = net_stat.packets_sent

    measures = 1
    last_net_in = 0
    last_net_out = 0
    last_pack_in = 0
    last_pack_out = 0

    while measures < 10:
        
        time.sleep(5)

        net_stat = psutil.net_io_counters(pernic=True, nowrap=True)[inf]

        net_in_2 = net_stat.bytes_recv
        net_out_2 = net_stat.bytes_sent

        pack_in_2 = net_stat.packets_recv
        pack_out_2 = net_stat.packets_sent

        net_in = round((net_in_2 - net_in_1) / 1024 / 1024, 3)
        net_out = round((net_out_1 - net_out_2) / 1024 / 1024, 3)

        pack_in = round((pack_in_2 - pack_in_1) / 1024 / 1024, 3)
        pack_out = round((pack_out_2 - pack_out_1) / 1024 / 1024, 3)

        print(f"WLAN measure {measures}")
        print(f"Current wlan net-usage:\nIN: {net_in} MB/s, OUT: {net_out} MB/s")
        print(f"Current wlan package traffic:\nIN: {pack_in}, OUT: {pack_out}")

        current_net_in = (net_in_2 - last_net_in)/1000000
        print(f"Current wlan usage IN: {current_net_in} MB/s")
        current_net_out = (net_out_2 - last_net_out)/1000000
        print(f"Current wlan usage OUT: {current_net_in} MB/s")
        current_pack_in = (pack_in_2 - last_pack_in)
        print(f"Current wlan packages IN: {current_pack_in}")
        current_net_out = (pack_out_2 - last_pack_out)
        print(f"Current wlan packages OUT: {current_net_in}")

        last_net_in = net_in_2
        
        if current_net_in > 1:
            event = (f"Warning, Net-use, WLAN, Current wlan net-usage IN: {net_in} MB/s")
            logfile(event)
        elif current_net_out < -0.5:
            event = (f"Warning, Net-use, WLAN, Current wlan net-usage OUT: {net_out} MB/s")
            logfile(event)
        elif current_pack_in > 200000:
            event = (f"Warning, Package traffic, WLAN, Current wlan package traffic IN: {pack_in}")
            logfile(event)
        elif current_net_out < -1:
            event = (f"Warning, Package traffic, WLAN, Current wlan package traffic OUT: {pack_out}")
            logfile(event)

        measures += 1


def ethernet_usage(inf = "Ethernet"):
    net_stat = psutil.net_io_counters(pernic=True, nowrap=True)[inf]

    net_in_1 = net_stat.bytes_recv
    net_out_1 = net_stat.bytes_sent

    pack_in_1 = net_stat.packets_recv
    pack_out_1 = net_stat.packets_sent

    measures = 1
    last_net_in = 0
    last_net_out = 0
    last_pack_in = 0
    last_pack_out = 0

    while measures < 10:
        
        time.sleep(1)

        net_stat = psutil.net_io_counters(pernic=True, nowrap=True)[inf]

        net_in_2 = net_stat.bytes_recv
        net_out_2 = net_stat.bytes_sent

        pack_in_2 = net_stat.packets_recv
        pack_out_2 = net_stat.packets_sent

        net_in = round((net_in_2 - net_in_1) / 1024 / 1024, 3)
        net_out = round((net_out_1 - net_out_2) / 1024 / 1024, 3)

        pack_in = round((pack_in_2 - pack_in_1) / 1024 / 1024, 3)
        pack_out = round((pack_out_2 - pack_out_1) / 1024 / 1024, 3)

        print(f"Ethernet measure {measures}")
        print(f"Current ethernet net-usage:\nIN: {net_in} MB/s, OUT: {net_out} MB/s")
        print(f"Current ethernet package traffic:\nIN: {pack_in}, OUT: {pack_out}")

        current_net_in = (net_in_2 - last_net_in)/1000000
        print(f"Current ethernet usage IN: {current_net_in} MB/s")
        current_net_out = (net_out_2 - last_net_out)/1000000
        print(f"Current ethernet usage OUT: {current_net_in} MB/s")
        current_pack_in = (pack_in_2 - last_pack_in)
        print(f"Current ethernet packages IN: {current_pack_in}")
        current_net_out = (pack_out_2 - last_pack_out)
        print(f"Current ethernet packages OUT: {current_net_in}")

        last_net_in = net_in_2
        
        if current_net_in > 1:
            event = (f"Warning, Net-use, ETHERNET, Current ethernet net-usage IN: {net_in} MB/s")
            logfile(event)
        elif current_net_out < -0.5:
            event = (f"Warning, Net-use, ETHERNET, Current ethernet net-usage OUT: {net_out} MB/s")
            logfile(event)
        elif current_pack_in > 200000:
            event = (f"Warning, Package traffic, ETHERNET, Current ethernet package traffic IN: {pack_in}")
            logfile(event)
        elif current_net_out < -1:
            event = (f"Warning, Package traffic, ETHERNET, Current ethernet package traffic OUT: {pack_out}")
            logfile(event)

        measures += 1

def network_monitor():
    ethernet_usage()
    wlan_usage()


