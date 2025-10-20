from tkinter import *

import pandas
import ttkthemes
from tkinter import ttk, messagebox, filedialog
import  pymysql

def iexit():
    result=messagebox.askyesno('Confirm', 'Do you want to exit?')
    if result:
        root.destroy()
    else:
        pass

def export_data():
    url=filedialog.asksaveasfile(mode='w', defaultextension='.csv')
    indexing=studentTable.get_children()
    newlist=[]
    for index in indexing:
        content=studentTable.item(index)
        datalist=content['values']
        newlist.append(datalist)


    table=pandas.DataFrame(newlist,columns=['ID','Name','Email','Address','Gender','DOB','Added Date','Added Time'])
    table.to_csv(url,index=False)
    messagebox.showinfo('Data exported','Data is saved Successfully')






def update_student():
    def update_data():
        query = '''
        UPDATE student 
        SET name=%s, mobile=%s, email=%s, address=%s, gender=%s, dob=%s, added_date=%s, added_time=%s 
        WHERE id=%s
        '''
        mycursor.execute(query, (
            nameEntry.get(),
            phoneEntry.get(),
            emailEntry.get(),
            addressEntry.get(),
            genderEntry.get(),
            dobEntry.get(),
            date,
            current_time,
            idEntry.get()
        ))
        con.commit()
        messagebox.showinfo("Updated", "Data updated successfully",parent=update_window)
        update_window.destroy()
        show_student()


    update_window = Toplevel()
    update_window.title('Search Student')
    update_window.grab_set()
    update_window.resizable(False, False)

    # ---- UI ----
    idLabel = Label(update_window, text="Student ID", font=('Times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=20)
    idEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    idEntry.grid(row=0, column=1, padx=20, pady=10)

    nameLabel = Label(update_window, text="Name", font=('Times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=20)
    nameEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    nameEntry.grid(row=1, column=1, padx=20, pady=10)

    phoneLabel = Label(update_window, text="Phone no", font=('Times new roman', 20, 'bold'))
    phoneLabel.grid(row=2, column=0, padx=30, pady=20)
    phoneEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    phoneEntry.grid(row=2, column=1, padx=20, pady=10)

    emailLabel = Label(update_window, text="Email", font=('Times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=20)
    emailEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    emailEntry.grid(row=3, column=1, padx=20, pady=10)

    addressLabel = Label(update_window, text="Address", font=('Times new roman', 20, 'bold'))
    addressLabel.grid(row=4, column=0, padx=30, pady=20)
    addressEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    addressEntry.grid(row=4, column=1, padx=20, pady=10)

    genderLabel = Label(update_window, text="Gender", font=('Times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=20)
    genderEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    genderEntry.grid(row=5, column=1, padx=20, pady=10)

    dobLabel = Label(update_window, text="D.O.B", font=('Times new roman', 20, 'bold'))
    dobLabel.grid(row=6, column=0, padx=30, pady=20)
    dobEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
    dobEntry.grid(row=6, column=1, padx=20, pady=10)

    update_student_button = ttk.Button(update_window, text="Update Student",command=update_data)
    update_student_button.grid(row=7, columnspan=2, pady=15)

    indexing=studentTable.focus()
    content= studentTable.item(indexing)
    listdata= content['values']
    idEntry.insert(0, listdata[0])
    nameEntry.insert(0, listdata[1])
    phoneEntry.insert(0, listdata[2])
    emailEntry.insert(0, listdata[3])
    addressEntry.insert(0, listdata[4])
    genderEntry.insert(0, listdata[5])
    dobEntry.insert(0, listdata[6])



def show_student():
    query = 'select * from student'
    mycursor.execute(query)
    fetched = mycursor.fetchall()
    studentTable.delete(*studentTable.get_children())
    for data in fetched:
        studentTable.insert('', END, values=data)









def delete_student():
    # Get the selected row
    indexing = studentTable.focus()
    if indexing == "":
        messagebox.showwarning("Selection Error", "Please select a student to delete.")
        return

    content = studentTable.item(indexing)
    contentID = content["values"][0]

    # Confirm deletion
    confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete Student ID {contentID}?")
    if confirm:
        try:
            query = 'DELETE FROM student WHERE id=%s'
            mycursor.execute(query, (contentID,))
            con.commit()
            studentTable.delete(indexing)
            messagebox.showinfo("Deleted", f"Student ID {contentID} deleted successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete student.\n\n{e}")

        query = 'select * from student'
        mycursor.execute(query)
        fetched = mycursor.fetchall()
        studentTable.delete(*studentTable.get_children())
        for data in fetched:
            studentTable.insert('',END,values=data)


def search_student():

        def search_data():
            # Corrected query
            query = '''
            SELECT * FROM student
            WHERE id=%s OR name=%s OR email=%s OR mobile=%s OR address=%s OR gender=%s OR dob=%s
            '''

            # Fetch user input safely
            values = (
                idEntry.get(),
                nameEntry.get(),
                emailEntry.get(),
                phoneEntry.get(),
                addressEntry.get(),
                genderEntry.get(),
                dobEntry.get()
            )

            try:
                mycursor.execute(query, values)
                fetched_data = mycursor.fetchall()

                # Clear previous data
                studentTable.delete(*studentTable.get_children())

                # Insert new search results
                for data in fetched_data:
                    studentTable.insert('', END, values=data)

                if not fetched_data:
                    messagebox.showinfo("Result", "No matching student found.")

            except Exception as e:
                messagebox.showerror("Error", f"Search failed:\n{e}")

        # Now create the search window
        update_window = Toplevel()
        update_window.title('Search Student')
        update_window.grab_set()
        update_window.resizable(False, False)

        # ---- UI ----
        idLabel = Label(update_window, text="Student ID", font=('Times new roman', 20, 'bold'))
        idLabel.grid(row=0, column=0, padx=30, pady=20)
        idEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        idEntry.grid(row=0, column=1, padx=20, pady=10)

        nameLabel = Label(update_window, text="Name", font=('Times new roman', 20, 'bold'))
        nameLabel.grid(row=1, column=0, padx=30, pady=20)
        nameEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        nameEntry.grid(row=1, column=1, padx=20, pady=10)

        phoneLabel = Label(update_window, text="Phone no", font=('Times new roman', 20, 'bold'))
        phoneLabel.grid(row=2, column=0, padx=30, pady=20)
        phoneEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        phoneEntry.grid(row=2, column=1, padx=20, pady=10)

        emailLabel = Label(update_window, text="Email", font=('Times new roman', 20, 'bold'))
        emailLabel.grid(row=3, column=0, padx=30, pady=20)
        emailEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        emailEntry.grid(row=3, column=1, padx=20, pady=10)

        addressLabel = Label(update_window, text="Address", font=('Times new roman', 20, 'bold'))
        addressLabel.grid(row=4, column=0, padx=30, pady=20)
        addressEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        addressEntry.grid(row=4, column=1, padx=20, pady=10)

        genderLabel = Label(update_window, text="Gender", font=('Times new roman', 20, 'bold'))
        genderLabel.grid(row=5, column=0, padx=30, pady=20)
        genderEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        genderEntry.grid(row=5, column=1, padx=20, pady=10)

        dobLabel = Label(update_window, text="D.O.B", font=('Times new roman', 20, 'bold'))
        dobLabel.grid(row=6, column=0, padx=30, pady=20)
        dobEntry = Entry(update_window, font=('Times new roman', 20, 'bold'))
        dobEntry.grid(row=6, column=1, padx=20, pady=10)

        search_student_button = ttk.Button(update_window, text="Update Student", command=search_data)
        search_student_button.grid(row=7, columnspan=2, pady=15)


import time

def add_student():
    def add_data():
        if idEntry.get()=='' or nameEntry.get()=='' or phoneEntry.get()=='' or emailEntry.get()=='' or genderEntry.get()=='' or dobEntry.get()=='' :
            messagebox.showerror('Error','Please fill all fields',parent=add_window)
        else:
            try:
                query = 'insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s)'
                mycursor.execute(query,(idEntry.get(),nameEntry.get(),phoneEntry.get(),emailEntry.get(),addressEntry.get(),genderEntry.get(),dobEntry.get(),date,current_time))
                con.commit()
                result=messagebox.askyesno('Confirm','Data added successfully. Do you want to clean the form?',parent=add_window)
                if result:
                    idEntry.delete(0,END)
                    nameEntry.delete(0, END)
                    phoneEntry.delete(0, END)
                    emailEntry.delete(0, END)
                    addressEntry.delete(0, END)
                    genderEntry.delete(0, END)
                    dobEntry.delete(0, END)

                else:
                    pass
            except:
                messagebox.showerror('Error','ID must be unique',parent=add_window)
                return


            query= 'select * from student'
            mycursor.execute(query)
            fetched_data=mycursor.fetchall()
            studentTable.delete(*studentTable.get_children())
            for data in fetched_data:
                datalist=list(data)
                studentTable.insert('',END,values=datalist)





    add_window = Toplevel()
    add_window.grab_set()
    add_window.resizable(False,False)
    idLabel = Label(add_window, text="Student ID",font=('Times new roman',20,'bold'))
    idLabel.grid(row=0,column=0,padx=30,pady=20)
    idEntry = Entry(add_window, font=('Times new roman',20,'bold'))
    idEntry.grid(row=0,column=1,padx=20,pady=10)

    nameLabel = Label(add_window, text="Name", font=('Times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=20)
    nameEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    nameEntry.grid(row=1, column=1, padx=20, pady=10)

    phoneLabel = Label(add_window, text="Phone no", font=('Times new roman', 20, 'bold'))
    phoneLabel.grid(row=2, column=0, padx=30, pady=20)
    phoneEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    phoneEntry.grid(row=2, column=1, padx=20, pady=10)

    emailLabel = Label(add_window, text="Email", font=('Times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=20)
    emailEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    emailEntry.grid(row=3, column=1, padx=20, pady=10)

    addressLabel = Label(add_window, text="Address", font=('Times new roman', 20, 'bold'))
    addressLabel.grid(row=4, column=0, padx=30, pady=20)
    addressEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    addressEntry.grid(row=4, column=1, padx=20, pady=10)

    genderLabel = Label(add_window, text="Gender", font=('Times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=20)
    genderEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    genderEntry.grid(row=5, column=1, padx=20, pady=10)

    dobLabel = Label(add_window, text="D.O.B", font=('Times new roman', 20, 'bold'))
    dobLabel.grid(row=6, column=0, padx=30, pady=20)
    dobEntry = Entry(add_window, font=('Times new roman', 20, 'bold'))
    dobEntry.grid(row=6, column=1, padx=20, pady=10)

    add_student_button=ttk.Button(add_window, text="Add Student",command=add_data)
    add_student_button.grid(row=7,columnspan=2,pady=15)


def connect_database():
    import pymysql
    from tkinter import messagebox

    def connect():
        global mycursor, con
        try:
            # Step 1: Establish connection
            con = pymysql.connect(
                host='localhost',
                user='root',
                password='1234'
            )

            mycursor = con.cursor()

            # Step 2: Create database if not exists
            mycursor.execute('CREATE DATABASE IF NOT EXISTS Student_Management_System')
            con.commit()

            # Step 3: Use the database
            mycursor.execute('USE Student_Management_System')

            # Step 4: Create table if not exists
            query = '''
            CREATE TABLE IF NOT EXISTS student(
                id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(30),
                mobile VARCHAR(30),
                email VARCHAR(30),
                address VARCHAR(100),
                gender VARCHAR(30),
                dob VARCHAR(20),
                added_date VARCHAR(50),
                added_time VARCHAR(50)
            )
            '''
            mycursor.execute(query)
            con.commit()

            # Step 5: Success message + enable buttons
            messagebox.showinfo('Success', 'Database connected and ready to use!', parent=connectWindow)
            connectWindow.destroy()
            addstudentButton.config(state=NORMAL)
            searchstudentButton.config(state=NORMAL)
            updatestudentButton.config(state=NORMAL)
            showstudentButton.config(state=NORMAL)
            exportdataButton.config(state=NORMAL)
            deletestudentButton.config(state=NORMAL)
            exitButton.config(state=NORMAL)

        except pymysql.MySQLError as e:
            messagebox.showerror('Database Error', f'Failed to connect or execute SQL:\n\n{e}', parent=connectWindow)

        except Exception as e:
            messagebox.showerror('Error', f'Something went wrong:\n\n{e}', parent=connectWindow)

    connectWindow= Toplevel()
    connectWindow.grab_set()
    connectWindow.geometry("470x250+730+230")
    connectWindow.title("Database Connection")
    connectWindow.resizable(False,False)

    hostnameLabel = Label(connectWindow, text="Host Name",font=("Arial",20,"bold"))
    hostnameLabel.grid(row=0,column=0,padx=10)
    hostnameEntry = Entry(connectWindow,font=("roman",20,"bold"),bd=2)
    hostnameEntry.grid(row=0,column=1,padx=10,pady=10)

    usernameLabel = Label(connectWindow, text="User Name", font=("Arial", 20, "bold"))
    usernameLabel.grid(row=1, column=0, padx=10)

    usernameEntry = Entry(connectWindow, font=("roman", 20, "bold"), bd=2)
    usernameEntry.grid(row=1, column=1, padx=10, pady=10)

    passwordLabel = Label(connectWindow, text="Password", font=("Arial", 20, "bold"))
    passwordLabel.grid(row=2, column=0, padx=10)

    passwordEntry = Entry(connectWindow, font=("roman", 20, "bold"), bd=2)
    passwordEntry.grid(row=2, column=1, padx=10, pady=10)

    connectButton=ttk.Button(connectWindow,text='Connect',command= connect)
    connectButton.grid(row=4,column=1,padx=10,pady=10)

count=0
text=''
def slider():
    global text,count
    if count==len(s):
        count=0
        text=''
    text=text+s[count]
    sliderLabel.config(text=text)
    count+=1
    sliderLabel.after(100,slider)


def clock():
    global date, current_time
    date = time.strftime('%d/%m/%Y')
    current_time = time.strftime('%H:%M:%S')
    dateTimeLabel.config(text=f'  Date: {date}\nTime: {current_time}')
    dateTimeLabel.after(1000, clock)


root =ttkthemes.ThemedTk()
root.get_themes()
root.set_theme('radiance')


root.geometry('1275x800+0+0')
root.resizable(0,0)
root.title('Student management system')

dateTimeLabel=Label(root,text='Hello',font=('times new roman',20,'bold'))
dateTimeLabel.place(x=5,y=5)
clock()
s= 'Student Management System'
sliderLabel= Label(root,font=('airel',28,'italic','bold'),width=30)
sliderLabel.place(x=300,y=0)
slider()

connectButton=ttk.Button(root,text='Connect Database',command=connect_database)
connectButton.place(x=1100,y=0)

leftFrame = Frame(root)
leftFrame.place(x=50,y=100,width=300,height=600)

logo_image = PhotoImage(file='students.png')
logo_Label=Label(leftFrame,image=logo_image)
logo_Label.grid(row=0,column=0)

addstudentButton= ttk.Button(leftFrame,text='Add Student',state=DISABLED,command=add_student)
addstudentButton.grid(row=1,column=0,pady=15)

searchstudentButton= ttk.Button(leftFrame,text='Search Student',state=DISABLED,command=search_student)
searchstudentButton.grid(row=2,column=0,pady=15)

deletestudentButton= ttk.Button(leftFrame,text='Delete Student',state=DISABLED,command=delete_student)
deletestudentButton.grid(row=3,column=0,pady=15)

updatestudentButton= ttk.Button(leftFrame,text='Update Student',state=DISABLED,command=update_student)
updatestudentButton.grid(row=4,column=0,pady=15)

showstudentButton= ttk.Button(leftFrame,text='Show Student',state=DISABLED,command=show_student)
showstudentButton.grid(row=5,column=0,pady=15)

exportdataButton= ttk.Button(leftFrame,text='Export Data',state=DISABLED,command=export_data)
exportdataButton.grid(row=6,column=0,pady=15)

exitButton= ttk.Button(leftFrame,text='Exit',state=DISABLED,command=iexit)
exitButton.grid(row=7,column=0,pady=15)

rightFrame = Frame(root)
rightFrame.place(x=350,y=100,width=820,height=500)

scrollbarX= Scrollbar(rightFrame,orient=HORIZONTAL)
scrollbarY= Scrollbar(rightFrame,orient=VERTICAL)

studentTable=ttk.Treeview(rightFrame,columns=('ID','Name','Mobile No:','Email','Address','Gender','DOB'
             ,'Added Date','Added Time'),
                          xscrollcommand=scrollbarX.set,yscrollcommand=scrollbarY.set)
scrollbarX.config(command=studentTable.xview)
scrollbarY.config(command=studentTable.yview)
scrollbarX.pack(side=BOTTOM,fill=X)
scrollbarY.pack(side=RIGHT,fill=Y)
studentTable.pack(fill=BOTH,expand=1)
studentTable.heading('ID',text='ID')
studentTable.heading('Name',text='Name')
studentTable.heading('Mobile No:',text='Mobile NO:')
studentTable.heading('Email',text='Email')
studentTable.heading('Address',text='Address')
studentTable.heading('Gender',text='Gender')
studentTable.heading('DOB',text='D.O.B')
studentTable.heading('Added Date',text='Added Date')
studentTable.heading('Added Time',text='Added Time')



studentTable.column('ID',width=75,anchor=CENTER)
studentTable.column('Name',width=300,anchor=CENTER)
studentTable.column('Mobile No:',width=200,anchor=CENTER)
studentTable.column('Email',width=300,anchor=CENTER)
studentTable.column('Address',width=300,anchor=CENTER)
studentTable.column('Gender',width=100,anchor=CENTER)
studentTable.column('DOB',width=100,anchor=CENTER)
studentTable.column('Added Date',width=200,anchor=CENTER)
studentTable.column('Added Time',width=200,anchor=CENTER)


from tkinter import ttk

style = ttk.Style()
style.configure('Treeview',
                rowheight=40,      # usually around 25–40, 400 is way too big
                background='#fff',
                foreground='red4',
                font=('arial',15,'bold')) # '#00' is invalid, needs 3 or 6 hex digits
style.configure('Treeview.Heading',font=('arial',14,'bold'))








studentTable.config(show='headings')


root.mainloop()