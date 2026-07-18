from tkinter import *

# Create window
root = Tk()

# Set window title
root.title("GUI EXAMPLE")

# Set window size
root.geometry("300x200")

# Function for button click
def show_message():
    label.config(text="Welcome to Python GUI WORLD")

# Create button
button = Button(root, text="Click Me", command=show_message)

# Display button
button.pack(pady=20)

# Create label
label = Label(root, text="")

# Display label
label.pack()

# Run the GUI program
root.mainloop()
