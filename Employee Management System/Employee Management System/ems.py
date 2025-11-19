from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox
import database


#functions
def delete_all():
    result=messagebox.askyesno('confirm','Data erases permanently')
    if result:
        database.deleteall_records()
    else:
        pass
def show_all():
    treeview_data()
    searchEntry.delete(0,END)
    searchbox.set('search By')
def search_employee():
    if searchEntry.get()=='':
        messagebox.showerror('Error','Enter value to search')
    elif searchbox.get()=='search By':
        messagebox.showerror('Error','Please select an option')
    else:
        search_data=database.search(searchbox.get(),searchEntry.get())
        tree.delete(*tree.get_children())
        for employee in search_data:
            tree.insert('', END, values=employee)

def delete_employee():
    selected_item=tree.selection()
    if not selected_item:
        messagebox.showerror('Error','Select data to delete')
    else:
        database.delete(idEntry.get())
        treeview_data()
        clear()
        messagebox.showerror('Error','Data deleted')


def update_employee():
    selected_item=tree.selection()
    if not selected_item:
        messagebox.showerror('Error','Select data to update')
    else:
        database.update(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo('Success','Data is updated')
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
    rolebox.set('Select')
    genderbox.set('Select')
    salaryEntry.delete(0,END)
def treeview_data():
    employees=database.fetch_employees()
    tree.delete(*tree.get_children())
    for employee in employees:
        tree.insert('',END,values=employee)
def add_employee():
    if idEntry.get()=='' or phoneEntry.get()=='' or nameEntry.get()=='' or salaryEntry.get()=='':
        messagebox.showerror('Error','All fields are required')
    elif database.id_exists(idEntry.get()):
        messagebox.showerror('Error','Id already exists')
    elif not idEntry.get().startswith('52'):
        messagebox.showerror('Error','Invalid id format Id should start with 520')


    else:
        database.insert(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo('Success','Data added successfully')



#GUI
window=CTk()
window.title('Employee Management System')
window.geometry('1000x600+100+100')
window.resizable(False,False)
window.configure(fg_color='#161C30')
logo = CTkImage(Image.open('edark.jpg'),size=(1000, 100))
logolabel= CTkLabel(window, image=logo,text='Employee Details',font=('Goudy Old Style',50,'bold'))
logolabel.grid(row=0, column=0, columnspan=2)

leftframe=CTkFrame(window,fg_color='#161C30')
leftframe.grid(row=1,column=0)

idlabel=CTkLabel(leftframe,text='Id',font=('arial',18,'bold'))
idlabel.grid(row=0, column=0,padx=20,pady=15,sticky='w')

idEntry=CTkEntry(leftframe,font=('arial',15,'bold'),width=180)
idEntry.grid(row=0, column=1)

namelabel=CTkLabel(leftframe,text='Name',font=('arial',18,'bold'))
namelabel.grid(row=1, column=0,padx=20,pady=15,sticky='w')

nameEntry=CTkEntry(leftframe,font=('arial',15,'bold'),width=180)
nameEntry.grid(row=1, column=1)

phonelabel=CTkLabel(leftframe,text='Phone',font=('arial',18,'bold'))
phonelabel.grid(row=2, column=0,padx=20,pady=15,sticky='w')

phoneEntry=CTkEntry(leftframe,font=('arial',15,'bold'),width=180)
phoneEntry.grid(row=2, column=1)

rolelabel=CTkLabel(leftframe,text='Role',font=('arial',18,'bold'))
rolelabel.grid(row=3, column=0,padx=20,pady=15,sticky='w')

role_options=['Web Developer','Data analyst','Cloud Architect','Technical Writer','Data scientist','UX/UI Designer'
              'DevOps Engineer']
rolebox=CTkComboBox(leftframe,values=role_options,width=180,font=('arial',15,'bold'),state='readonly')
rolebox.grid(row=3,column=1)
rolebox.set('Select')

genderlabel=CTkLabel(leftframe,text='Gender',font=('arial',18,'bold'))
genderlabel.grid(row=4, column=0,padx=20,pady=15,sticky='w')

genders=['Male','Female','Others']
genderbox=CTkComboBox(leftframe,values=genders,width=180,font=('arial',15,'bold'),state='readonly')
genderbox.grid(row=4,column=1)
genderbox.set('Select')

salarylabel=CTkLabel(leftframe,text='Salary',font=('arial',18,'bold'))
salarylabel.grid(row=5, column=0,padx=20,pady=15,sticky='w')

salaryEntry=CTkEntry(leftframe,font=('arial',15,'bold'),width=180)
salaryEntry.grid(row=5, column=1)


rightframe=CTkFrame(window)
rightframe.grid(row=1,column=1)

search_options=['Id','Name','Phone','role','Gender','Salary']
searchbox=CTkComboBox(rightframe,values=search_options,state='readonly')
searchbox.grid(row=0,column=0)
searchbox.set('Select')

searchEntry=CTkEntry(rightframe)
searchEntry.grid(row=0,column=1,padx=10)

searchButton=CTkButton(rightframe,text='Search',command=search_employee)
searchButton.grid(row=0,column=2)

showallButton=CTkButton(rightframe,text='Show all',command=show_all)
showallButton.grid(row=0,column=3,pady=5)
tree=ttk.Treeview(rightframe,height=13)
tree.grid(row=1,column=0,columnspan=4)

tree['columns']=('Id','Name','Phone','Role','Gender','Salary')
tree.heading('Id',text='Id')
tree.heading('Name',text='Name')
tree.heading('Phone',text='Phone')
tree.heading('Role',text='Role')
tree.heading('Gender',text='Gender')
tree.heading('Salary',text='Salary')

tree.configure(show='headings')
tree.column('Id',anchor=CENTER,width=100)
tree.column('Name',anchor=CENTER,width=160)
tree.column('Role',anchor=CENTER,width=200)
tree.column('Phone',anchor=CENTER,width=160)
tree.column('Gender',anchor=CENTER,width=100)
tree.column('Salary',anchor=CENTER,width=140)

style=ttk.Style()
style.configure('Treeview.Heading',font=('aerial',16,'bold'))
style.configure('Treeview',font=('arial',15,'bold'),rowheight=30,background='#161C30',foreground='white')

scrollBar=ttk.Scrollbar(rightframe,orient=VERTICAL,command=tree.yview)
scrollBar.grid(row=1,column=4,sticky='ns')

tree.config(yscrollcommand=scrollBar.set)

buttonFrame=CTkFrame(window,fg_color='#161C30')
buttonFrame.grid(row=2,column=0,columnspan=2)

newButton=CTkButton(buttonFrame,text='New Employee',font=('arial',14,'bold'),width=160,corner_radius=15,command=lambda: clear(True))
newButton.grid(row=0,column=0,pady=10,padx=10)

addButton=CTkButton(buttonFrame,text='Add Employee',font=('arial',14,'bold'),width=160,corner_radius=15,command=add_employee)
addButton.grid(row=0,column=1,pady=10,padx=10)

updateButton=CTkButton(buttonFrame,text='Update Employee',font=('arial',14,'bold'),width=160,corner_radius=15,command=update_employee)
updateButton.grid(row=0,column=2,pady=10,padx=10)

deleteButton=CTkButton(buttonFrame,text='Delete Employee',font=('arial',14,'bold'),width=160,corner_radius=15,command=delete_employee)
deleteButton.grid(row=0,column=3,pady=10,padx=10)

deleteallButton=CTkButton(buttonFrame,text='Delete All',font=('arial',14,'bold'),width=160,corner_radius=15,command=delete_all   )
deleteallButton.grid(row=0,column=4,pady=10,padx=10)

treeview_data()
window.bind('<ButtonRelease>',selection)

window.mainloop()