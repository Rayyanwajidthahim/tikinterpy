from tikinter import *
window = Tk()
window.title("button experiment")
window.geometry("400x500")
def handle_keypress(event):
    """Print the charecter accsiated to the key pressed"""
    print(event.char)
window.bind("<Key>",handle_keypress)   
def handle_click(event):
    print("\n the button was clicked!")
button=Button(text="Click me budddy boy") 
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()   