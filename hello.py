import tkinter as tk
from tkinter import Label
from datetime import datetime

# List to hold parking spot statuses (initially all spots are empty)
num_spots = 10
parking_spots_status = ["empty"] * num_spots  # Initially, all spots are empty

# Set the number to check divisibility
divisible_by_number = 9  # All spots divisible by this number will be occupied

# Function to update parking status based on divisibility logic
    # Function to update parking status based on divisibility logic
def update_parking_status():
    for spot_id in range(len(parking_spots_status)):
        # If the index is divisible by the chosen number and is not the first spot (index 0), mark the spot as occupied
        if spot_id != 0 and spot_id % divisible_by_number == 0:
            parking_spots_status[spot_id] = "occupied"
        else:
            parking_spots_status[spot_id] = "empty"
    
    # Update all spot statuses in the UI
    for spot_id in range(len(parking_spots_status)):
        if parking_spots_status[spot_id] == "empty":
            parking_spots[spot_id].config(text="Spot Empty", bg="green")
        else:
            parking_spots[spot_id].config(text="Spot Occupied", bg="red")


# Function to update the time and date
def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    current_day = datetime.now().strftime("%A")
    label_time.config(text=current_time)
    label_day.config(text=f"Today: {current_day}")
    root.after(1000, update_time)  # Update time every second

# Create main window
root = tk.Tk()
root.title("Smart Parking System")
root.geometry("500x600")  # Adjust window size to fit multiple parking spots

# Create labels for displaying time and day
label_time = Label(root, font=("Arial", 24))
label_time.pack(pady=10)

label_day = Label(root, font=("Arial", 14))
label_day.pack(pady=5)

# Create a frame to hold the parking spots
parking_frame = tk.Frame(root)
parking_frame.pack(pady=20)

# Create a list to hold the parking spot buttons
parking_spots = []

# Create parking spots (buttons)
for i in range(num_spots):
    button = tk.Button(parking_frame, text="Spot Empty", width=15, height=2, font=("Arial", 14))
    button.grid(row=i//5, column=i%5, padx=10, pady=10)  # Arrange buttons in a 2-row layout
    parking_spots.append(button)

# Start updating parking status and time
update_parking_status()
update_time()

# Run the Tkinter event loop
root.mainloop()
