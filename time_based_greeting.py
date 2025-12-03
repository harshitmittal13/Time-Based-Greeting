import time  # Importing time module to work with current system time

# Getting current time in HH:MM:SS format
timestamp = time.strftime('%H:%M:%S')

# Displaying current time
print(timestamp)

# Extracting only the hour part from system time
hours = int(time.strftime('%H'))

# Printing greeting message based on time of the day
if (hours < 12):
    print("Good Morning")
elif (12 <= hours < 17):
    print("Good Afternoon")
elif (17 <= hours < 22):
    print("Good Evening")
else:
    print("Good Night")