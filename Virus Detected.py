#Import necessary libraries
from tkinter import*
from tkinter import messagebox
#Setup tkinter window
root=Tk()
root.geometry("200x200")
#Function for dispalying warnong message
#This will be called when the buuton  is clicked
#messagebox.showwarning("window name,"Text to tbe displayed)
def msg():
    messagebox.showwarning("Alert","Stop! Virus Found.")
#Adding button widget to window
button=Button(root,text="Scan for Virus",command=msg)
button.place(x=40,y=80)
#Entering main event loop
root.mainloop()

