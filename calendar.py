from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter import filedialog
import calendar

scr=Tk()
scr.geometry("400x400",)
scr.config(background="Cyan",bd=5,relief=GROOVE,width=700,height=700,borderwidth=10)

def show():
    screen2=Tk()
    screen2.config(bg="Yellow",width=600,heght=600,bd=10,relief=SUNKEN,borderwidth=15)
    Data=int(Year.get())
    print(calendar.calendar(Data))
    Content=(calendar.calendar(Data))
    Label(screen2,text="content").grid(padx=30)
    screen2.mainloop()

Label(scr,text="Calendar").pack(side="top",pady=15)
Label(scr,text="Enter the Year").pack(side="top",pady=15)
Year=Entry(scr)
Year.pack(side="top",pady=20)
Button(scr,text="Show Calendar",command=show).pack(side="top",pady=20,)

scr.mainloop()