import time

def countdown(seconds):
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1

    print("\nTime's up!")

# Get input from user
seconds = int(input("Enter the countdown time in seconds: "))
countdown(seconds)