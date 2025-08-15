import tkinter as tk

root = tk.Tk()
root.title("Google Window")
root.geometry("400x200")

button = tk.Button(root, text="hi")
button.pack(pady=50)

root.mainloop()