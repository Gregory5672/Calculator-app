#imports
import tkinter as tk
from turtle import right

#button values
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4

#colors defination
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"

#window setup
window = tk.Tk() #creates the window
window.title("Calculator") #sets the title of the window
window.resizable(False, False) #disables resizing of the window

frame = tk.Frame(window)
label = tk.Label(frame, text="0", font=("Arial", 45), background=color_black,
                 foreground=color_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we") #from west to east "we" and columnspan=4 means it will span across 4 columns


#create buttons
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tk.Button(frame, text=value, font=("Arial", 30),
                           width=column_count-1, height=1,
                           command=lambda value=value: button_clicked(value))
        button.grid(row=row+1, column=column)

        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

frame.pack()

#A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

#Def statements

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None


def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                NumB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + NumB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - NumB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA * NumB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(numA / NumB)

                clear_all() #reset A, B, operator after calculation


        elif value in "+-×÷": #500 +, *
            if operator is None:
                A = label["text"]
                operator = value
                label["text"] = "0"
                B = "0"

                operator = value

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

    else: #digits or .
        if value == ".":
            if "." not in label["text"]:
                label["text"] += value #append the decimal point to the label text
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value #replace 0 with the digit
            else:
                label["text"] += value #append the digit to the label text






#center the window on the screen
window.update() #updates the window to get the correct width and height
window_width = window.winfo_width() #gets the width of the window
window_height = window.winfo_height() #gets the height of the window
screen_width = window.winfo_screenwidth() #gets the width of the screen
screen_height = window.winfo_screenheight() #gets the height of the screen

window_x = int((screen_width / 2) - (window_width / 2)) #calculates the x position of the window
window_y = int((screen_height / 2) - (window_height / 2)) #calculates the y position of the window

#format "(W)x(H)+(X)+(Y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}") #sets the geometry of the window

window.mainloop() #starts the window loop









