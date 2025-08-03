from customtkinter import *
from PIL import Image
from tkinter import ttk,messagebox
import database


def delete_all():
    result=messagebox.askyesno('confirm','do you really want to delete all the records?')
    if result:
        database.deleteall_records()


def show_all():
    treeview_data()
    searchEntry.delete(0,END)
    searchbox.set('search by')




def search_employee():
    if searchEntry.get()=='':
        messagebox.showerror('error','enter value to search')
    elif searchbox.get()=='search By':
        messagebox.showerror('error', 'please select an option')
    else:
       searched_data=database.search(searchbox.get(),searchEntry.get())
       tree.delete(*tree.get_children())
    for employee in searched_data:
            tree.insert('',END,values=employee)

def delete_employee():
    selected_item=tree.selection()
    if not selected_item:
        messagebox.showerror('error', 'selected data to delete')
    else:
        database.delete(idEntry.get())
        treeview_data()
        clear()
        messagebox.showerror('error','data is deleted')



def update_employee():
    selected_item=tree.selection()
    if not selected_item:
        messagebox.showerror('error','selected data to update')
    else:
        database.update(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo('success','data is updated')

def selection(event):
    selected_item=tree.selection()
    if selected_item:
        row=tree.item(selected_item)['values']
        clear()
        idEntry.insert(0,row[0])
        nameEntry.insert(0,row[1])
        phoneEntry.insert(0,row[2])
        rolebox.set(row[3])
        genderbox.set(row[4])
        salaryEntry.insert(0,row[5])





def clear(value=False):
    if value:
        tree.selection_remove(tree.focus())


    idEntry.delete(0,END)
    nameEntry.delete(0,END)
    phoneEntry.delete(0,END)
    rolebox.set('web developer')
    genderbox.set('male')
    salaryEntry.delete(0,END)


def treeview_data():
    employees=database.fetch_employees()
    tree.delete(*tree.get_children())
    for employee in employees:
        tree.insert('',END,values=employee)




def add_employee():

    if idEntry.get()==''or phoneEntry.get()=='' or nameEntry.get()=='' or salaryEntry.get()=='':
        messagebox.showerror('error','all fields are required')

    elif database.id_exists(idEntry.get()):
        messagebox.showerror('error', ' id already exists')
    elif not  idEntry.get().startswith('EMP'):
        messagebox.showerror('error', ' invalid ID format.use EMP')

    else:
        database.insert(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        treeview_data()
        clear()

        messagebox.showinfo('success','data is added')





from customtkinter import CTkButton
from setuptools.logging import configure

window=CTk()
window.geometry('1000x1000+100+100')




window.title('Employee Management System')

window.configure(fg_color='#000000')




leftFrame = CTkFrame(window, width=500)
leftFrame.grid(row=1, column=0, sticky="nsew")

idLabel=CTkLabel(leftFrame, text='Id', font=('arial', 18, 'bold'))
idLabel.grid(row=0,column=0,padx=20,pady=15)

idEntry=CTkEntry(leftFrame, font=('arial', 15, 'bold'), width=180)
idEntry.grid(row=0,column=1)

nameLabel=CTkLabel (leftFrame, text='name', font=('arial', 18, 'bold'))
nameLabel.grid(row=1,column=0,padx=20,pady=15)


nameEntry=CTkEntry(leftFrame, font=('arial', 18, 'bold'),width=180)
nameEntry.grid(row=1,column=1)




phoneLabel=CTkLabel (leftFrame, text='phone', font=('arial', 18, 'bold'))
phoneLabel.grid(row=2,column=0,padx=20,pady=15,sticky='w')

phoneEntry=CTkEntry (leftFrame,font=('arial', 18, 'bold'),width=180)
phoneEntry.grid(row=2,column=1,pady=15)

roleLabel=CTkLabel (leftFrame, text='role', font=('arial', 18, 'bold'))
roleLabel.grid(row=3,column=0,padx=20,pady=15,sticky='w')
role_options=['web developer','cloud architect','techical writer','network engineer','data scientist','business analyst']
rolebox=CTkComboBox(leftFrame,values=role_options,width=180, font=('arial', 18, 'bold'),state='readonly')
rolebox.grid(row=3,column=1)
rolebox.set(role_options[0])

genderLabel=CTkLabel (leftFrame, text='gender', font=('arial', 18, 'bold'),)
genderLabel.grid(row=4,column=0,padx=20,pady=15,sticky='w')


gender_options=['male','female']
genderbox=CTkComboBox(leftFrame,values=gender_options,width=180, font=('arial', 18, 'bold'),state='readonly')
genderbox.grid(row=4,column=1)
genderbox.set('male')



salaryLabel=CTkLabel (leftFrame, text='salary', font=('arial', 18, 'bold'),text_color='white')
salaryLabel.grid(row=5,column=0,padx=20,pady=15,sticky='w')

salaryEntry=CTkEntry(leftFrame,font=('arial', 15, 'bold'),width=180)
salaryEntry.grid(row=5,column=1)

rightFrame = CTkFrame(window, width=500)
rightFrame.grid(row=1, column=1, sticky="nsew")
search_options=['id','name','phone','role','gender','salary']
searchbox=CTkComboBox(rightFrame,values=search_options,state='readonly')
searchbox.grid(row=0,column=0)
searchbox.set('search by')

searchEntry=CTkEntry (rightFrame)
searchEntry.grid(row=0,column=1)

searchButton=CTkButton(rightFrame,text='search',width=100,command=search_employee)
searchButton.grid(row=0,column=2)

showallButton=CTkButton(rightFrame,text='showall',width=100,command=show_all)
showallButton.grid(row=0,column=3,pady=5)

tree=ttk.Treeview(rightFrame,height=13)
tree.grid(row=1,column=0,columnspan=4)

tree['columns']=('id','name','phone','role','gender','salary')


tree.heading('id',text='id')
tree.heading('name',text='name')
tree.heading('phone',text='phone')
tree.heading('role',text='role')
tree.heading('gender',text='gender')
tree.heading('salary',text='salary')


tree.config(show='headings')


tree.column('id',width=100)
tree.column('name',width=160)
tree.column('phone',width=160)
tree.column('role',width=200)
tree.column('gender',width=100)
tree.column('salary',width=140)

style=ttk.Style()

style.configure('Treeview.Heading', font=('Arial', 18, 'bold'), foreground='black', background='#1a1a1a')
style.configure('Treeview', font=('Arial', 15), rowheight=40, background='#2e2e2e', fieldbackground='#2e2e2e', foreground='white')
Scrollbar=ttk.Scrollbar(rightFrame,orient=VERTICAL,command=tree.yview)
Scrollbar.grid(row=1,column=4,sticky='ns')

tree.config(yscrollcommand=Scrollbar.set)


buttonFrame=CTkFrame(window,fg_color='#000000')
buttonFrame.grid(row=2,column=0,columnspan=2,pady=10)

newbutton = CTkButton(buttonFrame, text='new employee', font=('arial', 15, 'bold'), width=160, corner_radius=15, command=lambda: clear(True))
newbutton.grid(row=0,column=0,pady=5)

addbutton=CTkButton(buttonFrame,text='add employee',font=('arial',15,'bold'),width=160,corner_radius=15,command=add_employee)
addbutton.grid(row=0,column=1,pady=5,padx=5)

updatebutton=CTkButton(buttonFrame,text='update employee',font=('arial',15,'bold'),width=160,corner_radius=15,command=update_employee)
updatebutton.grid(row=0,column=2,pady=5,padx=5)

deletebutton=CTkButton(buttonFrame,text='delete employee',font=('arial',15,'bold'),width=160,corner_radius=15,command=delete_employee)
deletebutton.grid(row=0,column=3,pady=5,padx=5)

deleteallbutton=CTkButton(buttonFrame,text='delete all',font=('arial',15,'bold'),width=160,corner_radius=15,command=delete_all)
deleteallbutton.grid(row=0,column=4,pady=5,padx=5)

treeview_data()


tree.bind('<ButtonRelease-1>', selection)









window.mainloop()