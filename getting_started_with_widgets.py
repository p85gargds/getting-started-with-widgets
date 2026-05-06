#importing the needed libraries
from tkinter import*
from datetime import date
root = Tk()
root.title("getting started with widgets")
root.geometry("400x300")
lbl = Label(text = "hey there!",fg = "white" , bg = "#072F5F" , height = 1 , width = 300)
name_lbl = Label(text = "Full Name" , bg = "#3895D3")
name_entry = Entry()
def display():
    name = name_entry.get()
    global message
    Message = "welcome to the application! \nToday's date is:"
    greet = "Hello "+name+"\n"
    text_box.insert(END , greet)
    text_box.insert(END , Message)   
    text_box.insert(END , date.today())
#add a text widget to display information or messages
text_box = Text(height=3)
#add button and give value of command as nme of the function
#press button display function will be called automatically
btn = Button(text="Begin", command = display , height = 1 , bg = "#1261A0" , fg = 'white')
#organise all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
#start the gui event loop
root.mainloop()















