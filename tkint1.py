from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk

root = Tk()
root.title("MSD System")
root.geometry("900x650")
root.configure(bg="#0B1120")
root.resizable(False, False)

# ================= LOGIN =================

def login():
    email = email_entry.get()
    password = password_entry.get()

    if email == "" or password == "":
        messagebox.showerror("Error", "All fields required")
        return

    if "@" not in email:
        messagebox.showerror("Error", "Invalid Email")
        return

    if len(password) < 4:
        messagebox.showerror("Error", "Password must be at least 4 characters")
        return

    messagebox.showinfo("Success", "Login Successful")
    open_dashboard()


def toggle():
    if password_entry.cget('show') == "*":
        password_entry.config(show="")
        show_btn.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_btn.config(text="Show")


# ================= DASHBOARD =================

def submit_data(name, age, course, py, java, address):
    if name.get() == "" or age.get() == "":
        messagebox.showerror("Error", "Name and Age required")
        return

    if not age.get().isdigit():
        messagebox.showerror("Error", "Age must be a number")
        return

    skills = []
    if py.get():
        skills.append("Python")
    if java.get():
        skills.append("Java")

    messagebox.showinfo(
        "Submitted",
        f"Name: {name.get()}\nAge: {age.get()}\nCourse: {course.get()}\nSkills: {', '.join(skills)}\nAddress: {address.get('1.0', END)}"
    )


def open_dashboard():
    dash = Toplevel(root)
    dash.title("MSD Student Dashboard")
    dash.geometry("900x650")
    dash.configure(bg="#0B1120")
    dash.resizable(False, False)

    border = Frame(dash, bg="#3B82F6", width=720, height=520, bd=4)
    border.place(relx=0.5, rely=0.5, anchor="center")

    card = Frame(border, bg="#0E2642", width=700, height=500)
    card.place(relx=0.5, rely=0.5, anchor="center")

    Label(card, text="MSD Student Form",
          font=('Arial', 22, 'bold'),
          bg="white", fg="#0B1120").pack(pady=20)

    form = Frame(card, bg="white")
    form.pack(pady=10)

    name = StringVar()
    age = StringVar()
    py = IntVar()
    java = IntVar()

    # Name
    Label(form, text="Full Name", font=('Arial', 13, 'bold'),
          bg="white").grid(row=0, column=0, padx=20, pady=10)

    Entry(form, textvariable=name, font=('Arial', 13), width=28).grid(row=0, column=1)

    # Age
    Label(form, text="Age", font=('Arial', 13, 'bold'),
          bg="white").grid(row=1, column=0, padx=20, pady=10)

    Entry(form, textvariable=age, font=('Arial', 13), width=28).grid(row=1, column=1)

    # Course
    Label(form, text="Course", font=('Arial', 13, 'bold'),
          bg="white").grid(row=2, column=0, padx=20, pady=10)

    course = ttk.Combobox(form,
                          values=["B.Tech", "BCA", "MCA", "MBA"],
                          width=26)
    course.grid(row=2, column=1)

    # Skills
    Label(form, text="Skills", font=('Arial', 13, 'bold'),
          bg="white").grid(row=3, column=0, padx=20, pady=10)

    skill_frame = Frame(form, bg="white")
    skill_frame.grid(row=3, column=1)

    Checkbutton(skill_frame, text="Python", variable=py, bg="white").pack(side=LEFT, padx=10)
    Checkbutton(skill_frame, text="Java", variable=java, bg="white").pack(side=LEFT, padx=10)

    # Address
    Label(form, text="Address", font=('Arial', 13, 'bold'),
          bg="white").grid(row=4, column=0, padx=20, pady=10)

    address = Text(form, width=30, height=4)
    address.grid(row=4, column=1)

    # Submit Button
    Button(card,
           text="Submit",
           bg="#04264D",
           fg="white",
           font=('Arial', 13, 'bold'),
           width=20,
           command=lambda: submit_data(name, age, course, py, java, address)
           ).pack(pady=30)


# ================= LOGIN UI =================

border = Frame(root, bg="#3B82F6", width=420, height=500, bd=4)
border.place(relx=0.5, rely=0.5, anchor="center")

login_card = Frame(border, bg="#9EBEF1", width=480, height=500)
login_card.place(relx=0.5, rely=0.5, anchor="center")

top = Frame(login_card, bg="white")
top.pack(pady=20)

# Image (optional)
try:
    img = Image.open(r"C:\Users\HP\Downloads\msdhoni.png")
    img = img.resize((100, 90))
    logo = ImageTk.PhotoImage(img)

    Label(top, image=logo, bg="white").pack()

except:
    Label(top, text="⭐", font=('Arial', 40),
          bg="#2269BA", fg="gold").pack()

Label(top, text="MSD System",
      font=('Arial', 22, 'bold'),
      bg="white").pack()

Label(login_card, text="Email",
      font=('Arial', 13, 'bold'),
      bg="white").pack()

email_entry = Entry(login_card, font=('Arial', 13), width=28)
email_entry.pack(pady=10, ipady=4)

Label(login_card, text="Password",
      font=('Arial', 13, 'bold'),
      bg="white").pack()

pass_frame = Frame(login_card, bg="white")
pass_frame.pack()

password_entry = Entry(pass_frame,
                       font=('Arial', 13),
                       width=22,
                       show="*")
password_entry.pack(side=LEFT, ipady=4)

show_btn = Button(pass_frame, text="Show", command=toggle)
show_btn.pack(side=LEFT, padx=5)

Checkbutton(login_card, text="Remember me", bg="white").pack(pady=10)

Button(login_card,
       text="Login",
       bg="#3B82F6",
       fg="white",
       font=('Arial', 15, 'bold'),
       width=18,
       command=login).pack(pady=25)

root.mainloop()