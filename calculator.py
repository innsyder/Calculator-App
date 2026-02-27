from tkinter import *

window = Tk()
window.title("Calculator")
window.config(padx=30, pady=30)

display = Entry(window, font=("Arial", 11), justify="right")
display.focus()
display.grid(row=0, column=0, columnspan=4)
operations = ["+", "-", "*", "/"]
result_displayed = False

def add_operation(op):
    global result_displayed
    
    current = display.get()
    
    if current == "":
        return # don`t allow operation
    if result_displayed:
        result_displayed = False
        display.insert(END, op)
        return
    if current[-1] in operations:
        # replace last operation
        display.delete(len(current) -1, END)
        display.insert(END, op)
    else:
        display.insert(END, op)
        
        
def add_number(number):
    global result_displayed
    if result_displayed:
        display.delete(0, END)
        result_displayed = False
        
    current = display.get()
    display.delete(0, END)
    display.insert(0, current + str(number))
    
def clear_display():
    display.delete(0, END)
    
def calculate():
    global result_displayed
    try:
        expression = display.get()
        result = eval(expression)
        display.delete(0, END)
        display.insert(0, result)
        result_displayed = True
    except:
        display.delete(0, END)
        display.insert(0, "Error")
        result_displayed = True
    
def add_percent():
    current = display.get()
    display.delete(0, END)
    display.insert(0, current + "%")
    
def backspace():
    current = display.get()
    if len(current) > 0:
        display.delete(len(current) -1, END)
    

# NUMBER BUTTON 
Button(window, text="1", width=4, height=2, command=lambda: add_number(1)).grid(row=3, column=0)
Button(window, text="2", width=4, height=2, command=lambda: add_number(2)).grid(row=3, column=1)
Button(window, text="3", width=4, height=2, command=lambda: add_number(3)).grid(row=3, column=2)
Button(window, text="4", width=4, height=2, command=lambda: add_number(4)).grid(row=2, column=0)
Button(window, text="5", width=4, height=2, command=lambda: add_number(5)).grid(row=2, column=1)
Button(window, text="6", width=4, height=2, command=lambda: add_number(6)).grid(row=2, column=2)
Button(window, text="7", width=4, height=2, command=lambda: add_number(7)).grid(row=1, column=0)
Button(window, text="8", width=4, height=2, command=lambda: add_number(8)).grid(row=1, column=1)
Button(window, text="9", width=4, height=2, command=lambda: add_number(9)).grid(row=1, column=2)
Button(window, text="0", width=4, height=2, command=lambda: add_number(0)).grid(row=4, column=1)

# OPERATOR BUTTON 
Button(window, text="/", width=4, height=2, command=lambda: add_operation("/")).grid(row=1, column=3)
Button(window, text="*", width=4, height=2, command=lambda: add_operation("*")).grid(row=2, column=3)
Button(window, text="-", width=4, height=2, command=lambda: add_operation("-")).grid(row=3, column=3)
Button(window, text="+", width=4, height=2, command=lambda: add_operation("+")).grid(row=4, column=3)

# CLEAR BUTTON, EQUAL, PERCENT, BACKSPACE
clear = Button(window, text="C", width=4, height=2, command=clear_display)
clear.grid(row=5, column=0)
eqaul_sign = Button(window, text="=", width=4, height=2, command=calculate)
eqaul_sign.grid(row=5, column=2, columnspan=2, sticky="nsew")    
percentage = Button(window, text="%", width=4, height=2, command=add_percent)
percentage.grid(row=4, column=2)             
Button(window, text=".", width=4, height=2, command=lambda: add_number(".")).grid(row=4, column=0)
delete = Button(window, text="⌫", width=4, height=2, command=backspace)
delete.grid(row=5, column=1)




window.mainloop()