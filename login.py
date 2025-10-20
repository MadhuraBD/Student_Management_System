from tkinter import *
from PIL import ImageTk
from tkinter import messagebox

def login():
    if usernameEntry.get()==''or PasswordEntry.get=='':
        messagebox.showerror('Error','Fields cannot be empty!')
    elif usernameEntry.get()=='Madhura' and PasswordEntry.get()=='1234':
        messagebox.showinfo('Success','Welcome Madhura!')
        window.destroy()
        import sms

    else:
        messagebox.showerror('Error','Please enter valid Username and Password!')

window=Tk()


window.geometry("1280x700+0+0")
window.title('Login of Student management System')
window.resizable(False,False)
backgroundImage=ImageTk.PhotoImage(file='bg.jpg')
bgLabel=Label(window,image=backgroundImage)
bgLabel.place(x=0,y=0)
loginFrame=Frame(window,bg='white')
loginFrame.place(x=400,y=150)

logoImage=PhotoImage(file='icon.png')
logoLabel=Label(loginFrame,image=logoImage)
logoLabel.grid(row=0,column=0,columnspan=2,pady=10)
usernameImage=PhotoImage(file='user.png')
usernameLabel=Label(loginFrame,image=usernameImage,text="Username",compound="left",
                    font=('Times New Roman',20,'bold'),bg='white')
usernameLabel.grid(row=1,column=0,pady=10)

usernameEntry=Entry(loginFrame,font=('Times New Roman',20,'bold'),bd=5,fg='black')
usernameEntry.grid(row=1,column=1,pady=10,padx=20)

PasswordImage=PhotoImage(file='lock.png')
PasswordImageLabel=Label(loginFrame,image=PasswordImage,text="Password",compound="left",
                    font=('Times New Roman',20,'bold'),bg='white')
PasswordImageLabel.grid(row=2,column=0,pady=10)

PasswordEntry=Entry(loginFrame,font=('Times New Roman',20,'bold'),bd=5,fg='black')
PasswordEntry.grid(row=2,column=1,pady=10,padx=20)
loginButton=Button(loginFrame,text="Login",font=('Times New Roman',20,'bold'),width=15,fg='white',
                   bg='cornflowerblue',activebackground='cornflowerblue',cursor='hand2',
                   command=login)
loginButton.grid(row=3,column=1,pady=10)

window.mainloop()
