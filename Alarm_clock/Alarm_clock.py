import time
import datetime
import winsound
import threading

sound_alarm = "my_music.mp3"

def snooze(target_time):
    print("Snoozing for 5 minutes...")
    target_time = datetime.datetime.now() + datetime.timedelta(minutes=5)
    target_time = target_time.strftime("%I:%M:%S %p")
    return target_time

def beep_continuously(stop_event):
    """Beep in a loop until stop_event is set"""
    while not stop_event.is_set():
        winsound.Beep(1000, 500)  # 1000Hz, 500ms each
        time.sleep(0.1)  # Small delay between beeps

def alarm(alarm_time):
    print(f"Setting alarm for {alarm_time}...")
    try:
        dt = datetime.datetime.strptime(alarm_time, "%I:%M:%S %p")
    except ValueError:
        raise ValueError("Time must be in format 'HH:MM:SS AM/PM'")
    target_time = dt.strftime("%I:%M:%S %p")

    while True:
        current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
        if current_time == target_time:
            print("Wake Up! Wake Up! Wake Up!")
            alarm_running = True
            stop_beep = threading.Event()
            
            # Start beeping in background thread
            beep_thread = threading.Thread(target=beep_continuously, args=(stop_beep,))
            beep_thread.daemon = True
            beep_thread.start()
            
            while alarm_running:
                # Ask user to snooze or turn off
                s = input("Do you want to snooze the alarm for 5 minutes? (y/n): ").lower()
                if s == 'y':
                    stop_beep.set()  # Stop beeping
                    target_time = snooze(target_time)
                    alarm_running = False
                    alarm(target_time)
                elif s == 'n':
                    stop_beep.set()  # Stop beeping
                    print("Alarm turned off.")
                    alarm_running = False
                    break
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
            if not alarm_running:
                break
        else:
            print(f"current time is {current_time}")
            time.sleep(1)

if __name__ == "__main__":
    print("welcome to alarm clock")
    alarm_time = input("Enter the time to set the alarm in HH:MM:SS AM/PM format: ")
    alarm(alarm_time)
    
