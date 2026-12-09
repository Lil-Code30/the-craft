from tkinter import Tk, Label, Button

windows = Tk()

label = Label(windows, text="Hello World!")
btn = Button(windows, text="Exit", command=windows.quit)


label["text"] = "Bye!"
label["foreground"] = "blue"


btn.grid()
label.grid(padx=10, pady=10)

# arguments of .grid() : column, columnspan, padx, pady, row, rowspan






windows.mainloop()