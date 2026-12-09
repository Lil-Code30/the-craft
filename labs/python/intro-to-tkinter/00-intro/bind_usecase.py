from tkinter import Tk, Button, Label, Entry

# def callback(event):
#     print(even.widget.cget("text"))
    

# root = Tk()
# btn1 = Button(root, text="Hello")
# btn1.bind("<Button-1>", callback)
# btn1.grid(padx=10, pady=10)

# root.mainloop()

class Display:
    def __init__(self):
        self.window = Tk()
        self.entry1 = Entry(self.window)
        self.label1 = Label(self.window, text="Enter your name: ")
        self.btn1 = Button(self.window, text="Submit", foreground="blue")
        
        self.btn1.bind("<Button-1>", self.onKeyPress)
        
        self.label1.grid(row=0, column=0, padx=2, pady=8)
        self.entry1.grid(row=0, column=3, padx=2, pady=8)
        self.btn1.grid(row=2, column=2, padx=5, pady=5)
        
        self.window.mainloop()
    
    def onKeyPress(self, event):
        if self.entry1.get():
            print(f"Hello Mr. {self.entry1.get()}")
        else:
            print("Key has been Pressed.")

display = Display()