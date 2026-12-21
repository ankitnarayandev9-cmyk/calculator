
import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "–"],
    ["1", "2", "3", "+"],
    ["0", ".", "✓", "="],
]

right_symbols = ["÷", "×", "–", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

colour_light_gray = "#D4D4D2"
colour_black = "#1C1C1C"
colour_dark = "#505050"
colour_orange = "#FF9500"
colour_white = "white"

# Window setup
window = tkinter.Tk()
window.title("Calculator")

# Button function
def button_clicked(value):

    global A, B, operator

    if value in right_symbols:
        if value == "=":
            if operator is not None:
                B = label["text"]

                numA = float(A)
                numB = float(B)

                if operator == "+":
                    result = numA + numB
                elif operator == "–":
                    result = numA - numB
                elif operator == "×":
                    result = numA * numB
                elif operator == "÷":
                    if numB == 0:
                        label["text"] = "Error"
                        clear_all()
                        return
                    result = numA / numB

                label["text"] = remove_zero_decimal(result)
                A = label["text"]
                operator = None

        else:
            if operator is not None:
                B = label["text"]

                numA = float(A)
                numB = float(B)

                if operator == "+":
                    result = numA + numB
                elif operator == "–":
                    result = numA - numB
                elif operator == "×":
                    result = numA * numB
                elif operator == "÷":
                    if numB == 0:
                        label["text"] = "Error"
                        clear_all()
                        return
                    result = numA / numB

                A = remove_zero_decimal(result)
                label["text"] = A

            else:
                A = label["text"]

            operator = value
            label["text"] = "0"

    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    else:
        if value == ".":
            if "." not in label["text"]:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

#center the windwo
window.update() #update window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# Frame setup
frame = tkinter.Frame(window)

# Display label
label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=colour_black,
    foreground=colour_white,
    anchor="e",
    width=column_count
)

label.grid(
    row=0,
    column=0,
    columnspan=column_count,
    sticky="we"
)

# Create calculator buttons
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count-1,
            height=1,
            command=lambda value=value: button_clicked(value)
        )

        if value in top_symbols:
            button.config(
                foreground=colour_black,
                background=colour_light_gray
            )

        elif value in right_symbols:
            button.config(
                foreground=colour_white,
                background=colour_orange
            )

        else:
            button.config(
                foreground=colour_white,
                background=colour_dark
            )

        button.grid(row=row+1, column=column)

frame.pack()

#A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

window.mainloop()
