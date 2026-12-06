# pyinstaller --onefile --collect-all plyer "G:\My Drive\Programmings!\CODES.py\Dreamer's Projects!\Power_Manager.py"

import notification_function
import psutil # for battery sensors
import time
import winsound # for beep sound
import os
import send_bot_alert
import speak_function

# Speak Function
speak = speak_function.speak

# Notification function
notify = notification_function.notify

# Telegram Bot Alert Reminder
send_alert = send_bot_alert.send_alert

# Battery check logic
os.system("cls")
speak("Hey! I am 'Cell Aegis'!\nI'll notify you Whenever your Laptop's Battery Hit, 80 and 20 Percent!\nBut Remember, I'll Make Sure to Hibernate your PC in 15 seconds if not plugged at 15 Percent! ")

rule = set() # works as a small memory for percentage it has alreaded alerted

while True:
    battery = psutil.sensors_battery() 
    plugged = battery.power_plugged # checks wheather power plugged or not
    percentage = battery.percent # actual battery %

    if percentage <= 20 and percentage >= 16 and not plugged:
        low_thresholds = [20,18,16]
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print(f"Plug in the Charger, Battery is at {percentage}% Low")
        for low_bat in low_thresholds:
            low_level = f"low_{low_bat}"
            if low_level not in rule:
                if percentage <= low_bat:
                    rule.add(low_level)
                    send_alert(f"Hey Dreamer! Plug-in Your PC's Charger. It's getting less than {percentage}%")
                    notify("Low battery level 🪫","Please Plug In The Charger 🔌",10)
                    speak("Hey Dreamer, Please Plug In The Charger Right Now!")
                    print(f"=> Battery is {percentage}% charged!")
                    break

    elif percentage <= 15 and not plugged:
        rule.clear()
        send_alert("Hurry up! You only have 15 seconds to Plugin Your PC's Charger. It's Going to Hibernate")
        notify("Battery Level at 15% ⚡","System Hibernating in 15sec! 😵",10)
        speak("Dreamer, Please plugin the charger, it's 15 percent, otherwise it'll Hibernate in 30 seconds. You can also turn off Cell Aegis to not shutdown, but within 30 seconds! ")
        
        time.sleep(15)
        winsound.Beep(1000,1000)
        speak("Sorry Dreamer, I am Hibernating the PC Instantly!")
        os.system("shutdown /h")
        break

    elif percentage >= 80 and plugged:
        high_thresholds = [80,84,90,95,100]
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print(f"Plug Out the Charger, Battery is at {percentage}% High")
        for high_bat in high_thresholds:
            high_level = f"high_{high_bat}"
            if high_level not in rule:
                if percentage >= high_bat:
                    rule.add(high_level)
                    send_alert(f"Hey Dreamer! Disconnect Your PC's Charger. It's approaching over {percentage}%")
                    notify("Higher Battery Level 🔋","Please Disconnect The Charger 🔌",10)
                    speak("Dreamer, Please Disconnect The Charger!")
                    print(f"=> Battery is {percentage}% charged!")
                    break

    else:
        if plugged and percentage <80 and percentage >20:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print(f"==> Your PC is Charging! At {percentage}% 🔌!")
            rule.clear()
        
        else:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print(f"==> Your 'PC' is At {percentage}% Chargered ⚡!")
            rule.clear()

    time.sleep(15)
    os.system("cls")