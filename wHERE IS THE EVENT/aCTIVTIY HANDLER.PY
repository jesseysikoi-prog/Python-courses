from tkinter import *
window = Tk()
window.title("Event Handler")
window.geometry("100x100")
def handler_keypress(event):
    """Print the character associated with the key pressed."""
    print(event.char)
window.bind("<KeyPress>", handler_keypress)
def handler_click(event):
    print("The button was clicked.")
button = Button(window, text="Click Me")
button.pack
button.bind("<Button-1>", handler_click)
window.mainloop()
