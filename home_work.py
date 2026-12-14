import tkinter as tk

def change_color(value):
    r = red.get()
    g = green.get()
    b = blue.get()


    color = f'#{r:02x}{g:02x}{b:02}'
    root.config(bg=color)
    preview_label.config(bg=color)

root = tk.Tk()
root.title("Color Changer")
root.geometry("400x400")


tk.Label(root, text="Red:").pack()
red = tk.Scale(root, from_=0, to=255, orient="horizontal",
               command=change_color)
red.pack()

tk.Label(root, text="Green:").pack()
green = tk.Scale(root, from_=0, to=255, orient="horizontal",
                 command=change_color)
green.pack()   

tk.Label(root, text="Blue:").pack()
blue = tk.Scale(root, from_=0, to=255, orient="horizontal",
                command=change_color)
blue.pack()

preview = tk.Frame(root, width=200, height=200, bg="white")
preview.pack(pady=20)

root.mainloop