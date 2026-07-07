from tkinter import *
from tkinter import ttk
root = Tk()

def print_info(widget, depth=0):
    widget_class=widget.winfo_class()
    widget_width = widget.winfo_width()
    widget_height = widget.winfo_height()
    widget_x = widget.winfo_x()
    widget_y = widget.winfo_y()
    print("   "*depth + f"{widget_class} width={widget_width} height={widget_height}  x={widget_x} y={widget_y}")
    for child in widget.winfo_children():
        print_info(child, depth+1)

root.title("Kalkulyator")
root.geometry("400x500")

label = Label(text = "Hello evryone")
label.pack()

btn1=ttk.Button(text = "1")
btn1.place(x = 20, y = 20)

btn2 = ttk.Button(text = "2")
#btn2.pack(padx="20", pady="40")
btn2.place(x = 100, y = 20)

btn3 = ttk.Button(text = "3")
#btn3.pack(anchor="e")
btn3.place(x = 180, y = 20)

btn4 = ttk.Button(text = "4")
#btn4.pack(anchor="w")
btn4.place(x = 20, y = 50)

btn5 = ttk.Button(text = "5")
#btn5.pack(anchor="center")
btn5.place(x = 100, y = 50)

btn6 = ttk.Button(text = "6")
#btn6.pack(anchor="e")
btn6.place(x = 180, y = 50)

btn7 = ttk.Button(text = "7")
#btn7.pack(anchor="w")
btn7.place(x = 20, y = 80)

btn8 = ttk.Button(text = "8")
#btn8.pack(anchor="center")
btn8.place(x = 100, y = 80)

btn9 = ttk.Button(text = "9")
#btn9.pack(anchor="e")
btn9.place(x = 180, y = 80)

btn0 = ttk.Button(text = "0")
#btn0.pack(anchor="center")
btn0.place(x = 100, y = 110)

btntchk = ttk.Button(text = ".")
btntchk.place(x = 180, y = 110)

btnplus = ttk.Button(text = "+")
#btnplus.pack(anchor="e")
btnplus.place(x = 20, y = 110)

btnminus = ttk.Button(text = "-")
#btnminus.pack(anchor="e")
btnminus.place(x = 260, y = 80)

btnprois = ttk.Button(text = "*")
#btnprois.pack(anchor = "e")
btnprois.place(x = 260, y = 50)

btndel = ttk.Button(text = "/")
#btndel.pack(anchor = "e")
btndel.place(x = 260, y = 20)

btnravno = ttk.Button(text = "=")
#btnravno.pack(anchor = "e")
btnravno.place(x = 260, y = 110)

btnud = ttk.Button(text = "<-")
btnud.place(x = 260, y = 0)

root.update
print_info(root)
root.mainloop()