from tkinter import *
import re
import math
from tkinter import messagebox
from PIL import ImageTk, Image


root = Tk()

img = Image.open("calculator.png").convert("RGBA")

# resize to a reasonable icon size
img = img.resize((48, 48), Image.LANCZOS)  # or (32, 32)

# convert Pillow image to Tk image
icon = ImageTk.PhotoImage(img)

# set as window icon
root.iconphoto(True, icon)

for c in range(3):
    root.grid_columnconfigure(c, weight=1)
for r in range(0, 12):  # enough rows for your layout
    root.grid_rowconfigure(r, weight=1)

root.resizable(0, 0)
root.title("Calculator")
root.configure(background="black")
root.geometry("400x600")
display = Entry(root, width=40, borderwidth=5, font=("Arial", 22))
display.grid(row=0, column=0, columnspan=3, padx=11, pady=10)


def click_button(number):
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + str(number))


def equal_sign():
    expr = display.get()

    # Replace ^ with ** for power
    expr = expr.replace("^", "**")

    # Replace ln with log
    expr = expr.replace("ln", "log")

    # Replace π with math.pi
    expr = expr.replace("π", "pi")

    # Degrees mode -> wrap sin() & cos()
    if angle_mode.get() == "deg":
        expr = apply_degree_mode(expr)

    safe_env = {
        "__builtins__": None,
        "sin": math.sin,
        "cos": math.cos,
        "sqrt": math.sqrt,
        "log": math.log,
        "pi": math.pi,
        "e": math.e,
        "math": math,
        "tan": math.tan,
        "abs": abs,
    }

    try:
        result = eval(expr, safe_env)

        # fix tiny floating errors
        if isinstance(result, float) and abs(result) < 1e-10:
            result = 0.0

        display.delete(0, END)
        display.insert(0, result)

    except Exception:
        display.delete(0, END)
        display.insert(0, "Error")
        messagebox.showerror("Error", "Invalid expression.")


def e_fn():
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + str(math.e))


def apply_degree_mode(expr):
    # sin(x) → sin(math.radians(x))
    expr = re.sub(r"sin\(([^()]*)\)", r"sin(math.radians(\1))", expr)

    # cos(x) → cos(math.radians(x))
    expr = re.sub(r"cos\(([^()]*)\)", r"cos(math.radians(\1))", expr)

    return expr


def asdm_button(operator):
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + str(operator))


def sqroot_fn():
    now = display.get()
    display.delete(0, END)
    display.insert(0, "sqrt(")


def power_fn():
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + "^")


def clear_fn():
    now = display.get()
    if now:
        display.delete(len(now) - 1, END)
    else:
        messagebox.showinfo("Info", "Nothing to clear.")


def dec_fn():
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + ".")


def pib_fn():
    now = display.get()
    display.delete(0, END)
    display.insert(0, str(now) + str(math.pi))


def ln_fn():
    display.insert(0, "ln(")


angle_mode = StringVar(value="rad")
Radiobutton(root, text="Radians", variable=angle_mode, value="rad").grid(
    row=11, column=0, sticky="nswe"
)
Radiobutton(root, text="Degrees", variable=angle_mode, value="deg").grid(
    row=11, column=1, sticky="nswe"
)


b1 = Button(
    root,
    text="7",
    width=5,
    height=2,
    command=lambda: click_button(7),
    font=("Arial", 12),
)
b1.grid(row=2, column=0, padx=0, pady=0, sticky="nswe")
b2 = Button(
    root,
    text="8",
    width=5,
    height=2,
    command=lambda: click_button(8),
    font=("Arial", 12),
)
b2.grid(row=2, column=1, sticky="nswe")
b3 = Button(
    root,
    text="9",
    width=5,
    height=2,
    command=lambda: click_button(9),
    font=("Arial", 12),
)
b3.grid(row=2, column=2, sticky="nswe")
b4 = Button(
    root,
    text="4",
    width=5,
    height=2,
    command=lambda: click_button(4),
    font=("Arial", 12),
)
b4.grid(row=3, column=0, sticky="nswe", padx=0, pady=0)

b5 = Button(
    root,
    text="5",
    width=5,
    height=2,
    command=lambda: click_button(5),
    font=("Arial", 12),
)
b5.grid(row=3, column=1, sticky="nswe")

b6 = Button(
    root,
    text="6",
    width=5,
    height=2,
    command=lambda: click_button(6),
    font=("Arial", 12),
)
b6.grid(row=3, column=2, sticky="nswe")

b7 = Button(
    root,
    text="1",
    width=5,
    height=2,
    command=lambda: click_button(1),
    font=("Arial", 12),
)
b7.grid(row=4, column=0, padx=0, sticky="nswe")

b8 = Button(
    root,
    text="2",
    width=5,
    height=2,
    command=lambda: click_button(2),
    font=("Arial", 12),
)
b8.grid(row=4, column=1, sticky="nswe")

b9 = Button(
    root,
    text="3",
    width=5,
    height=2,
    command=lambda: click_button(3),
    font=("Arial", 12),
)
b9.grid(row=4, column=2, sticky="nswe")

b0 = Button(
    root,
    text="0",
    width=5,
    height=2,
    command=lambda: click_button(0),
    font=("Arial", 12),
)
b0.grid(row=5, column=1, sticky="nswe")
b_equal = Button(
    root,
    text="=",
    width=5,
    height=2,
    command=equal_sign,
    bg="Green",
    fg="White",
    font=("Arial", 12),
)
b_equal.grid(row=1, column=2, sticky="nswe")

quit_button = Button(
    root,
    text="Quit",
    width=5,
    height=2,
    command=root.quit,
    bg="red",
    fg="white",
    font=("Arial", 12),
)
quit_button.grid(row=11, column=2, sticky="nswe")
plus = Button(
    root,
    text="+",
    width=5,
    bg="Orange",
    height=2,
    command=lambda: asdm_button("+"),
    font=("Arial", 12),
)
plus.grid(row=5, column=0, sticky="nswe")
minus = Button(
    root,
    text="—",
    width=5,
    bg="Orange",
    height=2,
    command=lambda: asdm_button("-"),
    font=("Arial", 12),
)
minus.grid(row=5, column=2, sticky="nswe")
multiply = Button(
    root,
    text="x",
    width=5,
    bg="Orange",
    height=2,
    command=lambda: asdm_button("*"),
    font=("Arial", 12),
)
multiply.grid(row=6, column=1, sticky="nswe")
divide = Button(
    root,
    text="/",
    width=5,
    bg="Orange",
    height=2,
    command=lambda: asdm_button("/"),
    font=("Arial", 12),
)
divide.grid(row=6, column=0, sticky="nswe")
all_clear = Button(
    root,
    text="AC",
    width=5,
    height=2,
    bg="Blue",
    fg="White",
    command=lambda: display.delete(0, END),
    font=("Arial", 12),
)
all_clear.grid(row=1, column=1, sticky="nswe")
clear = Button(
    root,
    text="C",
    width=5,
    height=2,
    command=clear_fn,
    bg="Blue",
    fg="White",
    font=("Arial", 12),
)
clear.grid(row=1, column=0, sticky="nswe")
decimal_point = Button(
    root, text=".", width=5, height=2, bg="Orange", command=dec_fn, font=("Arial", 12)
)
decimal_point.grid(row=6, column=2, sticky="nswe")
pi_button = Button(
    root, text="π", width=5, height=2, command=pib_fn, font=("Arial", 12)
)
pi_button.grid(row=7, column=0, sticky="nswe")
e_button = Button(root, text="e", width=5, height=2, command=e_fn, font=("Arial", 12))
e_button.grid(row=7, column=1, sticky="nswe")

sqroot_button = Button(
    root, text="sqroot", width=5, height=2, command=sqroot_fn, font=("Arial", 12)
)
sqroot_button.grid(row=9, column=0, sticky="nswe")

power_button = Button(
    root, text="^", width=5, height=2, command=power_fn, font=("Arial", 12)
)
power_button.grid(row=7, column=2, sticky="nswe")
ln_button = Button(
    root, text="ln", width=5, height=2, command=ln_fn, font=("Arial", 12)
)
ln_button.grid(row=8, column=0, sticky="nswe")
sine_button = Button(
    root,
    text="sin",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "sin("),
    font=("Arial", 12),
)
sine_button.grid(row=8, column=1, sticky="nswe")
cosine_button = Button(
    root,
    text="cos",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "cos("),
    font=("Arial", 12),
)
cosine_button.grid(row=8, column=2, sticky="nswe")

tan_button = Button(
    root,
    text="tan",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "tan("),
    font=("Arial", 12),
)
tan_button.grid(row=9, column=1, sticky="nswe")
bracket1_button = Button(
    root,
    text="(",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "("),
    font=("Arial", 12),
)
bracket1_button.grid(row=10, column=1, sticky="nswe")
bracket2_button = Button(
    root,
    text=")",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), ")"),
    font=("Arial", 12),
)
bracket2_button.grid(row=10, column=2, sticky="nswe")
sq_button = Button(
    root,
    text="^2",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "^2"),
    font=("Arial", 12),
)
sq_button.grid(row=10, column=0, sticky="nswe")
abs_button = Button(
    root,
    text="abs",
    width=5,
    height=2,
    command=lambda: display.insert(len(display.get()), "abs("),
    font=("Arial", 12),
)
abs_button.grid(row=9, column=2, sticky="nswe")
root.mainloop()
