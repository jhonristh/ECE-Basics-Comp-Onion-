import tkinter as tk
from tkinter import messagebox



"""
==========================================()()()()()()()()()===========================================================
"""

def open_gwa_calculator(parent):
    """PH Engineering GWA: Σ(grade×units)/Σunits"""
    gwa_window = tk.Toplevel(parent)
    gwa_window.title("GWA Calculator")
    gwa_window.geometry("420x380")
    gwa_window.resizable(False, False)
    gwa_window.configure()

    # Modal behavior
    gwa_window.transient(parent)
    gwa_window.grab_set()

    grades = []
    units = []

    # Title
    tk.Label(gwa_window, text="General Weighted Average Calculator",
             font=("Arial", 16, "bold"), bg="#f5f5f5").pack(pady=15)

    # Inputs
    input_frame = tk.Frame(gwa_window, bg="#f5f5f5")
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="Grade:", font=("Arial", 12), bg="#f5f5f5").grid(row=0, column=0, padx=10, pady=8)
    grade_entry = tk.Entry(input_frame, font=("Arial", 12), width=8, justify="center")
    grade_entry.grid(row=0, column=1, padx=5)

    tk.Label(input_frame, text="Units:", font=("Arial", 12), bg="#f5f5f5").grid(row=0, column=2, padx=10, pady=8)
    unit_entry = tk.Entry(input_frame, font=("Arial", 12), width=8, justify="center")
    unit_entry.grid(row=0, column=3, padx=5)

    def add_subject():
        try:
            grade = float(grade_entry.get())
            unit = float(unit_entry.get())
            if 0 < grade <= 5.0 and unit > 0:  # PH grading 1.0-5.0
                grades.append(grade)
                units.append(unit)
                status_label.config(text=f"✅ {len(grades)} subject(s) added")
                grade_entry.delete(0, tk.END)
                unit_entry.delete(0, tk.END)
            else:
                raise ValueError("Invalid range")
        except ValueError:
            messagebox.showerror("❌ Invalid Input", "Grade: 1.0-5.0\nUnits: >0")

    tk.Button(input_frame, text="➕ Add Subject", command=add_subject,
              bg="#4CAF50", fg="white", font=("Arial", 11, "bold"),
              relief=tk.FLAT, padx=20).grid(row=1, column=1, columnspan=2, pady=15)

    # Results
    tk.Button(gwa_window, text="🧮 Compute GWA", command=lambda: compute_gwa(),
              bg="#2196F3", fg="white", font=("Arial", 14, "bold"),
              relief=tk.FLAT, height=2).pack(pady=20)

    status_label = tk.Label(gwa_window, text="0 subjects added",
                            font=("Arial", 11), bg="#f5f5f5")
    status_label.pack(pady=5)

    result_label = tk.Label(gwa_window, text="GWA: --",
                            font=("Arial", 20, "bold"), bg="#f5f5f5", fg="#333")
    result_label.pack(pady=10)

    def compute_gwa():
        if not grades:
            messagebox.showwarning("⚠️ No Data", "Add at least one subject first!")
            return
        total_quality_points = sum(g * u for g, u in zip(grades, units))
        total_units = sum(units)
        gwa = total_quality_points / total_units
        result_label.config(text=f"GWA: {gwa:.2f}", fg="#2E7D32" if gwa <= 2.0 else "#D32F2F")
        status_label.config(text=f"📊 {len(grades)} subjects, {total_units:.1f} units")

    # Close properly
    def on_closing():
        gwa_window.grab_release()
        gwa_window.destroy()

    gwa_window.protocol("WM_DELETE_WINDOW", on_closing)
    grade_entry.focus()
