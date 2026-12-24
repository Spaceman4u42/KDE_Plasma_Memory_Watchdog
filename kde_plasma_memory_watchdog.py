import os,json
print(json.dumps(dict(tool='KDE_Plasma_Memory_Watchdog',load=os.getloadavg())))
