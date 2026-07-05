import secrets
import tkinter 
import string
root = tkinter.Tk()
root.title("PASSWORD GENERATOR")
root.geometry("500x500")
def label_1():
    label_1 = tkinter.Label(root,text = "PASSWORD GENERATOR", font = ("Helvetica",20),bg = "grey",
                        fg = "white")
    label_1.pack(pady = 20)
def slider():
    global number
    number = tkinter.Scale(root, from_= 8, to = 15, orient = "horizontal",
                    command = "on_scroll", sliderlength =20, length=400, width= 30)
    
    number.pack(pady = 20)


     

     
    
    
    
def output():
    global output_box
    output_box = tkinter.Text(root, font = ("Arial", 20, "bold"), width = 30, height = 1)
    output_box.pack()
    
def generate_password():
    global password
    length = number.get()
    alphabets = string.ascii_letters + string.digits + string.punctuation
    password = "".join(secrets.choice(alphabets) for i in range(length))
    output_box.delete(1.0, tkinter.END)
    output_box.insert(tkinter.END ,password)

    
def button_to_copy():
    copied_pass = output_box.get(1.0, tkinter.END)
    root.clipboard_clear()
    root.clipboard_append(copied_pass)
    status_label.config(text="✅ Copied!")

    
    
    
    
label_1()
slider()
output()
button_generate = tkinter.Button(root,text = "GENERATE", font = ("Helvetica",20),
                        bg = "grey",
                        fg = "white",
                        command = generate_password) 
button_generate.pack(pady = 20)
copy_button = tkinter.Button(root,text = "COPY TO CLIPBOARD", font = ("Helvetica",20),
                        bg = "grey",
                        fg = "white",
                        command = button_to_copy)
    
copy_button.pack(pady = 50)
status_label = tkinter.Label(root, text="", font=("Arial", 12), fg="green")
status_label.pack()

root.mainloop()