'''from tkinter import *
from PIL import Image, ImageTk
root = Tk()
root.title('image')
root.geometry('400x400')
upload = Image.open("sky.jpg")
image = ImageTk.PhotoImage(upload)

# Add image to Tkinter Label
label = Label(root, image=image, height=350, width=300)
label.place(x=50, y=0)
label2 = Label(root, text="This is how you add image in Tkinter Window")
label2.place(x=40, y=360)

# Run the application
root.mainloop()'''

'''from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert","Stop!!!!!!!!  Virus is found 🦠🦠🦠🦠🦠🦠🦠")

button = Button(root,text="Scan for Virus", command=msg)
button.place(x=40,y=80)

root.mainloop()

X-------------------X------------------X-----------------X

'''

from tkinter import*

root =Tk()
root.geometry("400x300")
root.title("main")

def topwin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")
    l2= Label(top,text = "This is toplevel window")
    l2.pack()
    top.mainloop()
    

l = Label(root,text = "This is a root window")
btn = Button(root,text = "Click here to open anotherwondow", command = topwin)

l.pack()
btn.pack()
root.mainloop()



