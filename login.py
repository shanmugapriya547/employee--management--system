from customtkinter import *
from PIL import Image
from tkinter import messagebox

def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
       messagebox.showerror('Error','All fields are requried')
    elif usernameEntry.get()=='prithivi'and passwordEntry.get()=='1692005':
        messagebox.showinfo('success','login is successful')
        root.destroy()
        import ems
    else:
        messagebox.showerror('Error','wrong credentials')


root=CTk()
root.geometry('930*478')



root.title('employee management system')
image= CTkImage(Image.open('21404.jpg'),size=(930,478))
imageLabel=CTkLabel(root,image=image,text='')
imageLabel.place(x=0,y=0)
headingLabel=CTkLabel(root,text='Employee Management System',bg_color='#000000',font=('goudy old style',20,'bold'))
headingLabel.place(x=20,y=100)

usernameEntry=CTkEntry(root,placeholder_text='Enter your username',width=180)
usernameEntry.place(x=50,y=150)

passwordEntry=CTkEntry(root,placeholder_text='Enter your password',width=180,show='*',)
passwordEntry.place(x=50,y=200)

loginButton=CTkButton(root,text='login',cursor='hand2',command=login)
loginButton.place(x=70,y=250)


root.mainloop()