from customtkinter import *
from PIL import Image
from tkinter import messagebox


def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','All fields are required')
    elif usernameEntry.get()=='akshay' and passwordEntry.get()=='Akshay@11':
        messagebox.showinfo('Welcome','Login Successful')
        root.destroy()
        import ems
    else:
        messagebox.showerror('Error','Invalid credentials')

root = CTk()
root.geometry('1000x600')
root.resizable(0, 0)
root.title('Login page')


image = CTkImage(Image.open("cover.jpg"), size=(1000, 600))


imagelabel = CTkLabel(root, image=image, text="")
imagelabel.place(x=0, y=0)
headinglabel= CTkLabel(root,text='Employee Management System',bg_color='#EC9C57',font=('Goudy Old Style',50,'bold'),text_color='dark blue')
headinglabel.place(x=200,y=200)
usernameEntry= CTkEntry(root,placeholder_text='Enter your username',width=260,height=35,bg_color='#FAFAFA')
usernameEntry.place(x=365,y=285)
passwordEntry= CTkEntry(root,placeholder_text='Enter password',width=260,height=35,bg_color='#FAFAFA',show='*')
passwordEntry.place(x=365,y=330)
loginButton= CTkButton(root,text='Login',cursor='hand2',command=login)
loginButton.place(x=430,y=380)

root.mainloop()
