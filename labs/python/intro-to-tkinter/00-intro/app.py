from tkinter import Tk, Button, Label, Entry, Message, IntVar, LEFT, Radiobutton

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

# display = Display()

root =Tk()

v = IntVar()

label =Label(root, text="""Choose a 
programming language:""", 
padx=20, justify=LEFT)
label.grid(row=0, column=0, columnspan=2)

radionBtn1 = Radiobutton(root, text="Python", variable=v)
radionBtn2 = Radiobutton(root, text="Java", variable=v)

radionBtn1.grid(row=1, column=1)
radionBtn2.grid(row=2, column=1)

root.mainloop()

# master  =  Tk()

# whatever_you_do = "Whatever you do will be insignificant, but it is very important that you do it.\n(Mahatma Gandhi)"

# msg = Message(master, text=whatever_you_do, background='lightgreen', font=('times', 24, 'italic'))
# # msg.config(bg='lightgreen', font=('times', 24, 'italic'), width=150)
# msg.grid(rowspan=4, column=4)
# master.mainloop()
