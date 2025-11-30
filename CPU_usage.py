import psutil
import time
from colorama import Fore
current_CPU_usage=0
while True:
  current_CPU_usage=psutil.cpu_percent()
  if current_CPU_usage > 80:
    print(f"{Fore.LIGHTRED_EX}Alert..! CPU usage exceeds threshold: ",current_CPU_usage)
  else: print(f'{Fore.LIGHTGREEN_EX}CPU usage optimal: ',current_CPU_usage)
  time.sleep(1)

