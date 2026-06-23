
import tkinter

#buttons of caculator

buttons = [["AC","+/-","%","÷"],
            ["7","8","9","x"],
            ["4","5","6","-"],
            ["1","2","3","+"],
            ["0",".","clr","="]]


#length of rows and columns
row_length = len((buttons))#4
column_length = len(buttons[0])#5

#symbols in top and bottom
right = ["÷","x","-","+","="]
top = ["AC","+/-","%"]

#colors 
color_darkbeige = "#AB9685"
color_lightbeige = "#EBDED4"
color_brown = "#8B6C5C"


#window setup
window = tkinter.Tk() #window
window.title("CALCULATOR")
window.resizable(True,True) #height and width of window


# design
frame = tkinter.Frame(window)
label = tkinter.Label(frame, text = "0", font=("Bookman Old Style", 22), background =color_lightbeige,
foreground = color_darkbeige, anchor="e", width = column_length)
label.grid(row=0, column=0, columnspan=column_length, sticky="we")

for row in range(row_length):
    for column in range(column_length):
        value = buttons[row][column]
        button = tkinter.Button(frame, text=value, font=("Bookman Old Style", 22),width=column_length-1, height=1,
                                command=lambda value=value:button_click(value))
        
        if value in top:
            button.config(foreground=color_lightbeige, background=color_brown)
        elif value in right:
            button.config(foreground=color_lightbeige,background= color_darkbeige)
        else:
            button.config(foreground=color_darkbeige,background=color_lightbeige)

        
        button.grid(row=row+1, column = column)
frame.pack()

#A+B , A-B , A*B , A/B
A = "0"
operator = None
B = None
def clear_all():
    global A,B,operator
    A = "0"
    operator = None
    B = None
def remove_zero_decimal(num):
    if num%1 == 0 :
        num = int(num)
    return str(num)

def button_click(value):
    global right, top, label, A, B, operator
    if value == "clr":
        current = label["text"]

        if len(current) > 1:
            label["text"] = current[:-1]
        else:
            label["text"] = "0"

        return 
    if value in top:
        if value == "AC":
            clear_all()
            label['text'] = "0"
        elif value == "+/-":
            result = float(label["text"])* -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"])/100
            label["text"] = remove_zero_decimal(result)
    elif value in right :
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)
                if operator == '+':
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == '-':
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == 'x':
                    label["text"] = remove_zero_decimal(numA * numB)
                else:
                    operator == '÷'
                    label["text"] = remove_zero_decimal(numA / numB)
                    clear_all()


        elif operator is None:
            A = label["text"]
            label["text"] = "0"
            b = "0"

            operator = value
            
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "012345678":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

    



#center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))


#format "(w)x(h) + (x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()