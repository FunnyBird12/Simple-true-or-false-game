from  tkinter import *

def won():
   result_label.config(text="Yes,You won")

def lost():
    result_label.config(text="No,you lost")

window = Tk()
frame=Frame(window)
frame.place(relx=0.10,rely=0.10)
title = Label(frame,text="") #Enter your question
title.pack()
button = Button(frame,text="True",command=won)
button.pack()
button_2 = Button(frame,text="False",padx=0.10,pady=0.15,command=lost)
button_2.pack()

result_label = Label(frame,text="")
result_label.pack()

window.mainloop()