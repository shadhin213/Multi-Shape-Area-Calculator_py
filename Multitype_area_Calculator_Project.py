import tkinter as tk
from tkinter import ttk, messagebox

def calculate_area():
    shape = shape_select.get()

    try:
        # Circle
        if shape == "Circle":
            r = float(entry1.get())
            area = 3.1416 * r**2

        # Triangle
        elif shape == "Triangle":
            b = float(entry1.get())
            h = float(entry2.get())
            area = 0.5 * b * h

        # Rectangle
        elif shape == "Rectangle":
            l = float(entry1.get())
            w = float(entry2.get())
            area = l * w

        # Parallelogram
        elif shape == "Parallelogram":
            b = float(entry1.get())
            h = float(entry2.get())
            area = b * h

        # Rhombus
        elif shape == "Rhombus":
            d1 = float(entry1.get())
            d2 = float(entry2.get())
            area = 0.5 * d1 * d2

        # Quadrilateral (General formula)
        elif shape == "Quadrilateral":
            a = float(entry1.get())
            b = float(entry2.get())
            c = float(entry3.get())
            d = float(entry4.get())
            s = (a + b + c + d) / 2
            area = (s-a)*(s-b)*(s-c)*(s-d)
            if area < 0:
                raise ValueError("Invalid side lengths")
            area = area ** 0.5

        result_label.config(text=f"Area = {area:.2f}")

    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input!\n{e}")


def update_fields(event):
    shape = shape_select.get()

    for widget in input_frame.winfo_children():
        widget.destroy()

    global entry1, entry2, entry3, entry4

    if shape == "Circle":
        tk.Label(input_frame, text="Radius:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

    elif shape == "Triangle":
        tk.Label(input_frame, text="Base:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

        tk.Label(input_frame, text="Height:").grid(row=1, column=0)
        entry2 = tk.Entry(input_frame); entry2.grid(row=1, column=1)

    elif shape == "Rectangle":
        tk.Label(input_frame, text="Length:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

        tk.Label(input_frame, text="Width:").grid(row=1, column=0)
        entry2 = tk.Entry(input_frame); entry2.grid(row=1, column=1)

    elif shape == "Parallelogram":
        tk.Label(input_frame, text="Base:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

        tk.Label(input_frame, text="Height:").grid(row=1, column=0)
        entry2 = tk.Entry(input_frame); entry2.grid(row=1, column=1)

    elif shape == "Rhombus":
        tk.Label(input_frame, text="Diagonal 1:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

        tk.Label(input_frame, text="Diagonal 2:").grid(row=1, column=0)
        entry2 = tk.Entry(input_frame); entry2.grid(row=1, column=1)

    elif shape == "Quadrilateral":
        tk.Label(input_frame, text="Side A:").grid(row=0, column=0)
        entry1 = tk.Entry(input_frame); entry1.grid(row=0, column=1)

        tk.Label(input_frame, text="Side B:").grid(row=1, column=0)
        entry2 = tk.Entry(input_frame); entry2.grid(row=1, column=1)

        tk.Label(input_frame, text="Side C:").grid(row=2, column=0)
        entry3 = tk.Entry(input_frame); entry3.grid(row=2, column=1)

        tk.Label(input_frame, text="Side D:").grid(row=3, column=0)
        entry4 = tk.Entry(input_frame); entry4.grid(row=3, column=1)

# GUI Window
root = tk.Tk()
root.title("Multi-Shape Area Calculator")
root.geometry("450x500")

tk.Label(root, text="Select Shape:", font=("Arial", 12)).pack(pady=5)

shapes = ["Circle","Triangle","Rectangle","Parallelogram","Rhombus","Quadrilateral"]
shape_select = ttk.Combobox(root, values=shapes, state="readonly", font=("Arial", 11))
shape_select.pack(pady=5)
shape_select.bind("<<ComboboxSelected>>", update_fields)

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Button(root, text="Calculate Area", command=calculate_area, font=("Arial", 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 13), fg="blue")
result_label.pack(pady=10)

root.mainloop()
