#!/usr/bin/env python3

import calendar
import time
import os
from datetime import datetime

def display_calendar_and_clock():
    year = datetime.now().year
    month = datetime.now().month

    try:
        while True:
            #clear screen for all OS
            os.system('cls' if os.name == 'nt' else 'clear')

            #print current month's calendar
            print(calendar.month(year, month))

            #print live digital clock
            now = datetime.now()
            current_time = now.strftime("%H:%M:%S")
            print("\nDigital Clock: ", current_time)

            #refresh every 1 second
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
   display_calendar_and_clock() 