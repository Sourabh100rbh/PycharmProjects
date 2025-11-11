import tkinter as tk
from tkinter import ttk, messagebox
import re

# -------------------- MAIN APPLICATION --------------------
class StudentResultApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Student Result Application Form")
        self.root.geometry("1100x700")
        self.root.config(bg="#DDEEFF")

        # ------------ VARIABLES ------------
        self.name_var = tk.StringVar()
        self.roll_var = tk.StringVar()
        self.daa_var = tk.StringVar()
        self.python_var = tk.StringVar()
        self.ai_var = tk.StringVar()
        self.dbms_var = tk.StringVar()

        # Validation commands
        validate_roll = (root.register(self.validate_roll), "%P")
        validate_marks = (root.register(self.validate_marks), "%P")

        # ------------ HEADER ------------
        header_frame = tk.Frame(root, bg="#007ACC")
        header_frame.pack(fill=tk.X)

        tk.Label(header_frame, text="🎓 STUDENT RESULT MANAGEMENT SYSTEM 🎓",
                 font=("Arial Rounded MT Bold", 22), bg="#007ACC", fg="white", pady=10).pack()

        # ------------ FORM FRAME ------------
        form_frame = tk.LabelFrame(root, text="Enter Student Details", font=("Arial", 13, "bold"),
                                   bg="#E6F7FF", fg="#003366", padx=30, pady=20, relief=tk.GROOVE)
        form_frame.pack(pady=20, padx=20, fill="x")

        # Labels and Entries
        tk.Label(form_frame, text="Student Name:", font=("Arial", 12), bg="#E6F7FF").grid(row=0, column=0, sticky="w", pady=8)
        tk.Entry(form_frame, textvariable=self.name_var, width=35, font=("Arial", 12)).grid(row=0, column=1, pady=8, padx=10)

        tk.Label(form_frame, text="Roll Number:", font=("Arial", 12), bg="#E6F7FF").grid(row=1, column=0, sticky="w", pady=8)
        tk.Entry(form_frame, textvariable=self.roll_var, width=35, font=("Arial", 12),
                 validate="key", validatecommand=validate_roll).grid(row=1, column=1, pady=8, padx=10)

        # Subject Marks
        subjects = [("Marks in DAA:", self.daa_var),
                    ("Marks in Python:", self.python_var),
                    ("Marks in AI:", self.ai_var),
                    ("Marks in DBMS:", self.dbms_var)]

        for i, (label_text, var) in enumerate(subjects, start=2):
            tk.Label(form_frame, text=label_text, font=("Arial", 12), bg="#E6F7FF").grid(row=i, column=0, sticky="w", pady=8)
            tk.Entry(form_frame, textvariable=var, width=35, font=("Arial", 12),
                     validate="key", validatecommand=validate_marks).grid(row=i, column=1, pady=8, padx=10)

        # ------------ BUTTON FRAME ------------
        btn_frame = tk.Frame(root, bg="#DDEEFF")
        btn_frame.pack(pady=10)

        style = ttk.Style()
        style.configure("TButton", font=("Arial", 12, "bold"), padding=6)

        ttk.Button(btn_frame, text="✅ Calculate Result", command=self.calculate_result).grid(row=0, column=0, padx=15)
        ttk.Button(btn_frame, text="🧹 Clear", command=self.clear_form).grid(row=0, column=1, padx=15)
        ttk.Button(btn_frame, text="🗑️ Clear History", command=self.clear_history).grid(row=0, column=2, padx=15)
        ttk.Button(btn_frame, text="❌ Exit", command=root.quit).grid(row=0, column=3, padx=15)

        # ------------ RESULT TABLE FRAME ------------
        table_frame = tk.LabelFrame(root, text="Student Results", font=("Arial", 13, "bold"),
                                    bg="#F0FAFF", fg="#003366", padx=10, pady=10, relief=tk.GROOVE)
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)

        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")

        # Define column identifiers
        columns = ("roll", "name", "DAA", "Python", "AI", "DBMS", "total", "percent", "grade", "result")
        self.tree = ttk.Treeview(table_frame, columns=columns,
                                 xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set,
                                 show="headings", height=8)

        scroll_x.pack(side="bottom", fill="x")
        scroll_y.pack(side="right", fill="y")
        scroll_x.config(command=self.tree.xview)
        scroll_y.config(command=self.tree.yview)
        self.tree.pack(fill="both", expand=True)

        # Proper column heading mapping
        column_headings = {
            "roll": "Roll No",
            "name": "Name",
            "DAA": "DAA",
            "Python": "Python",
            "AI": "AI",
            "DBMS": "DBMS",
            "total": "Total Marks",
            "percent": "Percentage",
            "grade": "Grade",
            "result": "Result"
        }

        for col, heading in column_headings.items():
            self.tree.heading(col, text=heading)
            self.tree.column(col, anchor="center", width=100)

        # Treeview style
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#007ACC", foreground="white")
        style.configure("Treeview", font=("Arial", 11), rowheight=25)

        # ✅ Define highlight tags
        self.tree.tag_configure("pass", background="#C8E6C9")  # light green
        self.tree.tag_configure("fail", background="#FFCDD2")  # light red

        # ------------ FOOTER ------------
        footer = tk.Label(root, text="© 2025 Student Result Management | Designed by Manju Sharma",
                          bg="#007ACC", fg="white", font=("Arial", 10))
        footer.pack(side="bottom", fill=tk.X)

    # ------------ VALIDATION FUNCTIONS ------------
    def validate_roll(self, value):
        return value.isdigit() or value == ""

    def validate_marks(self, value):
        if value == "":
            return True
        return bool(re.match(r'^\d*\.?\d*$', value))

    # ------------ FUNCTION: CALCULATE RESULT ------------
    def calculate_result(self):
        try:
            name = self.name_var.get().strip()
            roll = self.roll_var.get().strip()

            if not name or not re.match(r'^[A-Za-z ]+$', name):
                messagebox.showerror("Invalid Name", "Student name must contain only alphabets and spaces.")
                return

            if not roll:
                messagebox.showwarning("Missing Data", "Please fill out Roll Number.")
                return

            if not all([self.daa_var.get(), self.python_var.get(), self.ai_var.get(), self.dbms_var.get()]):
                messagebox.showwarning("Missing Data", "Please enter marks for all subjects.")
                return

            daa = float(self.daa_var.get())
            python = float(self.python_var.get())
            ai = float(self.ai_var.get())
            dbms = float(self.dbms_var.get())

            # Range validation 0–100
            for subject, marks in {"DAA": daa, "Python": python, "AI": ai, "DBMS": dbms}.items():
                if marks < 0 or marks > 100:
                    messagebox.showerror("Invalid Marks", f"Marks for {subject} must be between 0 and 100.")
                    return

            # Subject-wise pass/fail
            pass_mark = 40
            subject_results = {
                "DAA": "Pass" if daa >= pass_mark else "Fail",
                "Python": "Pass" if python >= pass_mark else "Fail",
                "AI": "Pass" if ai >= pass_mark else "Fail",
                "DBMS": "Pass" if dbms >= pass_mark else "Fail",
            }

            total = daa + python + ai + dbms
            percent = total / 4
            overall_result = "Pass" if all(v == "Pass" for v in subject_results.values()) else "Fail"

            # Grade logic
            if percent >= 90:
                grade = "A+"
            elif percent >= 80:
                grade = "A"
            elif percent >= 70:
                grade = "B"
            elif percent >= 60:
                grade = "C"
            elif percent >= 50:
                grade = "D"
            else:
                grade = "F"

            # ✅ Highlighted Custom Popup Window
            popup = tk.Toplevel(self.root)
            popup.title("🎯 Student Result Summary")
            popup.geometry("420x400")
            popup.config(bg="#E8F8F5")

            tk.Label(popup, text="🎓 RESULT SUMMARY 🎓", font=("Arial Rounded MT Bold", 18),
                     bg="#E8F8F5", fg="#154360", pady=10).pack()

            info_frame = tk.Frame(popup, bg="#E8F8F5")
            info_frame.pack(pady=10)

            def highlight_row(label, value, color="#1A5276", bold=False):
                font_style = ("Arial", 12, "bold") if bold else ("Arial", 12)
                tk.Label(info_frame, text=label, bg="#E8F8F5", font=font_style, fg="#0B5345").grid(sticky="w")
                tk.Label(info_frame, text=value, bg="#E8F8F5", font=font_style, fg=color).grid(row=info_frame.grid_size()[1]-1, column=1, padx=15)

            highlight_row("Name:", name, "#1F618D", True)
            highlight_row("Roll No:", roll, "#1F618D", True)
            tk.Label(info_frame, text="-----------------------------", bg="#E8F8F5").grid(columnspan=2, pady=5)

            highlight_row("DAA Marks:", f"{daa} ({subject_results['DAA']})", "#117A65")
            highlight_row("Python Marks:", f"{python} ({subject_results['Python']})", "#117A65")
            highlight_row("AI Marks:", f"{ai} ({subject_results['AI']})", "#117A65")
            highlight_row("DBMS Marks:", f"{dbms} ({subject_results['DBMS']})", "#117A65")
            tk.Label(info_frame, text="-----------------------------", bg="#E8F8F5").grid(columnspan=2, pady=5)

            highlight_row("Total Marks:", f"{total}/400", "#B03A2E", True)
            highlight_row("Percentage:", f"{percent:.2f}%", "#6C3483", True)
            highlight_row("Grade:", grade, "#CA6F1E", True)
            highlight_row("Result:", overall_result, "#196F3D" if overall_result == "Pass" else "#C0392B", True)

            ttk.Button(popup, text="OK", command=popup.destroy).pack(pady=15)

            # Insert in Table
            tag = "pass" if overall_result == "Pass" else "fail"
            self.tree.insert("", "end", values=(
                roll, name,
                f"{daa} ({subject_results['DAA']})",
                f"{python} ({subject_results['Python']})",
                f"{ai} ({subject_results['AI']})",
                f"{dbms} ({subject_results['DBMS']})",
                total, f"{percent:.2f}%", grade, overall_result
            ), tags=(tag,))

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric marks only!")

    # ------------ FUNCTION: CLEAR FORM ------------
    def clear_form(self):
        self.name_var.set("")
        self.roll_var.set("")
        self.daa_var.set("")
        self.python_var.set("")
        self.ai_var.set("")
        self.dbms_var.set("")

    # ------------ FUNCTION: CLEAR HISTORY ------------
    def clear_history(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all results?"):
            for item in self.tree.get_children():
                self.tree.delete(item)
            self.clear_form()
            messagebox.showinfo("Cleared", "All result history has been cleared.")


# -------------------- RUN APP --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentResultApp(root)
    root.mainloop()
