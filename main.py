import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB_NAME = "students.db"


class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("950x620")
        self.root.minsize(820, 540)
        self.root.configure(bg="#f3f6fb")
        self.selected_student_id = None

        self.create_database()
        self.build_interface()
        self.load_students()

    def create_database(self):
        with sqlite3.connect(DB_NAME) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll_no TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    semester TEXT NOT NULL,
                    email TEXT
                )
            """)

    def build_interface(self):
        header = tk.Frame(self.root, bg="#183b66", padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(
            header, text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 20, "bold"), fg="white", bg="#183b66"
        ).pack(anchor="w")
        tk.Label(
            header, text="Add, view, search, update and delete student records",
            font=("Arial", 10), fg="#dce8f7", bg="#183b66"
        ).pack(anchor="w", pady=(5, 0))

        content = tk.Frame(self.root, bg="#f3f6fb", padx=20, pady=16)
        content.pack(fill="both", expand=True)

        form = tk.LabelFrame(
            content, text=" Student Details ", font=("Arial", 11, "bold"),
            bg="white", padx=14, pady=12
        )
        form.pack(fill="x")

        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.department_var = tk.StringVar()
        self.semester_var = tk.StringVar()
        self.email_var = tk.StringVar()

        fields = [
            ("Roll Number", self.roll_var),
            ("Student Name", self.name_var),
            ("Department", self.department_var),
            ("Semester", self.semester_var),
            ("Email (optional)", self.email_var),
        ]

        for index, (label, variable) in enumerate(fields):
            row, col = divmod(index, 3)
            cell = tk.Frame(form, bg="white")
            cell.grid(row=row, column=col, sticky="ew", padx=8, pady=7)
            tk.Label(cell, text=label, bg="white", fg="#344054",
                     font=("Arial", 9, "bold")).pack(anchor="w")
            entry = ttk.Entry(cell, textvariable=variable, width=30)
            entry.pack(fill="x", pady=(4, 0))
        for col in range(3):
            form.columnconfigure(col, weight=1)

        actions = tk.Frame(content, bg="#f3f6fb")
        actions.pack(fill="x", pady=12)

        ttk.Button(actions, text="Add Student", command=self.add_student).pack(side="left", padx=(0, 7))
        ttk.Button(actions, text="Update Selected", command=self.update_student).pack(side="left", padx=7)
        ttk.Button(actions, text="Delete Selected", command=self.delete_student).pack(side="left", padx=7)
        ttk.Button(actions, text="Clear Form", command=self.clear_form).pack(side="left", padx=7)

        search_frame = tk.Frame(content, bg="#f3f6fb")
        search_frame.pack(fill="x", pady=(2, 9))
        tk.Label(search_frame, text="Search by roll number or name:",
                 bg="#f3f6fb", font=("Arial", 10)).pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", padx=8)
        search_entry.bind("<KeyRelease>", lambda event: self.load_students())
        ttk.Button(search_frame, text="Show All", command=self.show_all).pack(side="left")

        table_frame = tk.Frame(content, bg="white")
        table_frame.pack(fill="both", expand=True)
        columns = ("roll_no", "name", "department", "semester", "email")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        headings = {
            "roll_no": "Roll Number", "name": "Student Name",
            "department": "Department", "semester": "Semester", "email": "Email"
        }
        widths = {"roll_no": 120, "name": 190, "department": 160, "semester": 100, "email": 220}
        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(column, width=widths[column], anchor="w")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(5, 0), pady=5)
        scrollbar.pack(side="right", fill="y", pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.select_student)

        self.status_var = tk.StringVar(value="Ready")
        tk.Label(content, textvariable=self.status_var, bg="#f3f6fb",
                 fg="#667085", anchor="w").pack(fill="x", pady=(8, 0))

    def get_form_data(self):
        data = {
            "roll_no": self.roll_var.get().strip(),
            "name": self.name_var.get().strip(),
            "department": self.department_var.get().strip(),
            "semester": self.semester_var.get().strip(),
            "email": self.email_var.get().strip(),
        }
        if not all(data[key] for key in ("roll_no", "name", "department", "semester")):
            messagebox.showwarning("Missing details", "Please fill in roll number, name, department and semester.")
            return None
        return data

    def add_student(self):
        data = self.get_form_data()
        if not data:
            return
        try:
            with sqlite3.connect(DB_NAME) as connection:
                connection.execute("""
                    INSERT INTO students (roll_no, name, department, semester, email)
                    VALUES (?, ?, ?, ?, ?)
                """, tuple(data.values()))
            self.load_students()
            self.clear_form()
            messagebox.showinfo("Success", "Student added successfully.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate roll number", "That roll number already exists. Please use a unique roll number.")

    def load_students(self, search_text=""):
        for item in self.tree.get_children():
            self.tree.delete(item)
        search_text = self.search_var.get().strip() if hasattr(self, "search_var") else search_text
        with sqlite3.connect(DB_NAME) as connection:
            if search_text:
                rows = connection.execute("""
                    SELECT id, roll_no, name, department, semester, email
                    FROM students
                    WHERE roll_no LIKE ? OR name LIKE ?
                    ORDER BY name
                """, (f"%{search_text}%", f"%{search_text}%")).fetchall()
            else:
                rows = connection.execute("""
                    SELECT id, roll_no, name, department, semester, email
                    FROM students ORDER BY name
                """).fetchall()
        for row in rows:
            student_id, *values = row
            self.tree.insert("", "end", iid=str(student_id), values=values)
        self.status_var.set(f"Total students shown: {len(rows)}")

    def select_student(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        self.selected_student_id = int(selected[0])
        values = self.tree.item(selected[0], "values")
        for variable, value in zip(
            (self.roll_var, self.name_var, self.department_var, self.semester_var, self.email_var),
            values
        ):
            variable.set(value)

    def update_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Select a student", "Please select a student from the table first.")
            return
        data = self.get_form_data()
        if not data:
            return
        try:
            with sqlite3.connect(DB_NAME) as connection:
                connection.execute("""
                    UPDATE students
                    SET roll_no=?, name=?, department=?, semester=?, email=?
                    WHERE id=?
                """, (*data.values(), self.selected_student_id))
            self.load_students()
            self.clear_form()
            messagebox.showinfo("Success", "Student details updated.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate roll number", "Another student already has that roll number.")

    def delete_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Select a student", "Please select a student from the table first.")
            return
        if not messagebox.askyesno("Confirm delete", "Are you sure you want to delete this student record?"):
            return
        with sqlite3.connect(DB_NAME) as connection:
            connection.execute("DELETE FROM students WHERE id=?", (self.selected_student_id,))
        self.load_students()
        self.clear_form()
        messagebox.showinfo("Deleted", "Student record deleted.")

    def clear_form(self):
        for variable in (self.roll_var, self.name_var, self.department_var, self.semester_var, self.email_var):
            variable.set("")
        self.selected_student_id = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def show_all(self):
        self.search_var.set("")
        self.load_students()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()
