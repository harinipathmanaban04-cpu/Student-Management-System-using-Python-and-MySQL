import mysql.connector
import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- DATABASE ----------------
db = mysql.connector.connect(
     host="localhost",
    user="root",
    password="halo06",
    database="studentdb" 
)

cursor = db.cursor()



def add_student():
    try:
        cursor.execute(
            "INSERT INTO students VALUES (%s,%s,%s,%s,%s)",
            (
                int(e_id.get()),
                e_name.get(),
                int(e_age.get()),
                e_dept.get(),
                float(e_marks.get())
            )
        )
        db.commit()
        messagebox.showinfo("Success", "Student Added")

    except:
        messagebox.showerror("Error", "Invalid Input")

def clear_fields():
    e_id.delete(0, tk.END)
    e_name.delete(0, tk.END)
    e_age.delete(0, tk.END)
    e_dept.delete(0, tk.END)
    e_marks.delete(0, tk.END)

def show_students():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def search_student():
    cursor.execute("SELECT * FROM students WHERE id=%s", (e_id.get(),))
    row = cursor.fetchone()

    if row:
        messagebox.showinfo("Found", str(row))
    else:
        messagebox.showerror("Not Found", "No Student")

def update_student():
    cursor.execute(
        "UPDATE students SET name=%s, age=%s, department=%s, marks=%s WHERE id=%s",
        (e_name.get(), e_age.get(), e_dept.get(), e_marks.get(), e_id.get())
    )
    db.commit()
    messagebox.showinfo("Updated", "Student Updated")

def delete_student():
    cursor.execute("DELETE FROM students WHERE id=%s", (e_id.get(),))
    db.commit()
    messagebox.showinfo("Deleted", "Student Deleted")

root = tk.Tk()
root.title("Student Management System")
root.geometry("800x500")
root.configure(bg="#2c3e50")


title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
)
title.pack(pady=10)


frame = tk.Frame(root, bg="#34495e")
frame.pack(pady=10)

tk.Label(frame, text="ID", bg="#34495e", fg="white").grid(row=0, column=0)
tk.Label(frame, text="Name", bg="#34495e", fg="white").grid(row=0, column=1)
tk.Label(frame, text="Age", bg="#34495e", fg="white").grid(row=0, column=2)
tk.Label(frame, text="Dept", bg="#34495e", fg="white").grid(row=0, column=3)
tk.Label(frame, text="Marks", bg="#34495e", fg="white").grid(row=0, column=4)

e_id = tk.Entry(frame)
e_name = tk.Entry(frame)
e_age = tk.Entry(frame)
e_dept = tk.Entry(frame)
e_marks = tk.Entry(frame)

e_id.grid(row=1, column=0)
e_name.grid(row=1, column=1)
e_age.grid(row=1, column=2)
e_dept.grid(row=1, column=3)
e_marks.grid(row=1, column=4)

btn_frame = tk.Frame(root, bg="#2c3e50")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=12, command=add_student, bg="#27ae60", fg="white").grid(row=0, column=0)
tk.Button(btn_frame, text="Show", width=12, command=show_students, bg="#2980b9", fg="white").grid(row=0, column=1)
tk.Button(btn_frame, text="Search", width=12, command=search_student, bg="#8e44ad", fg="white").grid(row=0, column=2)
tk.Button(btn_frame, text="Update", width=12, command=update_student, bg="#f39c12", fg="white").grid(row=0, column=3)
tk.Button(btn_frame, text="Delete", width=12, command=delete_student, bg="#e74c3c", fg="white").grid(row=0, column=4)
tk.Button(btn_frame, text="Clear", width=12, command=clear_fields, bg="#7f8c8d", fg="white").grid(row=0, column=5)


tree = ttk.Treeview(root, columns=("ID","Name","Age","Dept","Marks"), show="headings")

for col in ("ID","Name","Age","Dept","Marks"):
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.pack(fill="both", expand=True, pady=10)


show_students()

root.mainloop()