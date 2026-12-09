from tkinter import Tk, Button, Label, Frame

# arguments of .grid() : column, columnspan, padx, pady, row, rowspan

window = Tk()
window.title ="intro to grid()"

frame = Frame(window)
frame.grid(padx=10, pady=10)

for i in range(4):
    for j in range(3):
        text = ""
        
        if i == j:
            text = "✅"
        else:
            text = f"({i},{j})"
        btn = Button(window, text=text, padx=1, pady=3)
        btn.grid(row=i, column=j, padx=5, pady=7)

# label = Label(window, text="Yooooo! 🛑")
# label.grid(row=4, column=2)


window.mainloop()
        

