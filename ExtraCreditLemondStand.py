import tkinter as tk

# 1. Create the main window
root = tk.Tk()
root.title("LemondStand") # Set the window title
root.geometry("1700x1500") # Set the window size

# 3. Add a Button widget with an action
def on_button_click():
    print("Hi")

button = tk.Button(root, text="Buy Items", command=on_button_click) # Link the button to the function

button.pack() # Arrange the button

# 4. Start the main event loop
root.mainloop()
