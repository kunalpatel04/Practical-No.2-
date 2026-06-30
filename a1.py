import tkinter as tk
stack = [5, 15, 25]   
def refresh():
    listbox.delete(0, tk.END)
    for i in reversed(stack):
        listbox.insert(tk.END, i)

def push():
    val = entry.get()
    if val:
        stack.append(val)
        entry.delete(0, tk.END)
        refresh()

def pop():
    if stack:
        stack.pop()
        refresh()

def peek():
    if stack:
        label.config(text="Top Element: " + str(stack[-1]))
    else:
        label.config(text="Stack is Empty")
root = tk.Tk()
root.title("Stack GUI (Simple)")

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Push Value", command=push).pack()
tk.Button(root, text="Pop Value", command=pop).pack()
tk.Button(root, text="Peek Top", command=peek).pack()
listbox = tk.Listbox(root)
listbox.pack()

label = tk.Label(root, text="Top Element: None")
label.pack()

refresh()
root.mainloop()
