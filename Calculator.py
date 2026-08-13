import tkinter as tk
import math

Calc = ""

root = tk.Tk()
root.geometry("450x650")
root.title("Calculator")
root.config(bg="Grey")
root.resizable(False,False)

Screen = tk.Label(root, bg="Dark Green", width=27, height=3, text="", font=("Arial",20))
Screen.pack(pady=20)

ButtonNO1 = tk.Button(root, bg="Red", width=7, height=3, text="1", font=("Arial",12),command=lambda: func1())
ButtonNO1.place(x=90,y=140) #x=36, y=117

ButtonNO2 = tk.Button(root, bg="Red", width=7, height=3, text="2", font=("Arial",12),command=lambda: func2())
ButtonNO2.place(x=180,y=140) #x=36, y=117

ButtonNO3 = tk.Button(root, bg="Red", width=7, height=3, text="3", font=("Arial",12),command=lambda: func3())
ButtonNO3.place(x=270,y=140) #x=36, y=117

ButtonNO4 = tk.Button(root, bg="Red", width=7, height=3, text="4", font=("Arial",12),command=lambda: func4())
ButtonNO4.place(x=90,y=220) #x=36, y=117

ButtonNO5 = tk.Button(root, bg="Red", width=7, height=3, text="5", font=("Arial",12),command=lambda: func5())
ButtonNO5.place(x=180,y=220) #x=36, y=117

ButtonNO6 = tk.Button(root, bg="Red", width=7, height=3, text="6", font=("Arial",12),command=lambda: func6())
ButtonNO6.place(x=270,y=220) #x=36, y=117

ButtonNO7 = tk.Button(root, bg="Red", width=7, height=3, text="7", font=("Arial",12),command=lambda: func7())
ButtonNO7.place(x=90,y=300) #x=36, y=117

ButtonNO8 = tk.Button(root, bg="Red", width=7, height=3, text="8", font=("Arial",12),command=lambda: func8())
ButtonNO8.place(x=180,y=300) #x=36, y=117

ButtonNO9 = tk.Button(root, bg="Red", width=7, height=3, text="9", font=("Arial",12),command=lambda: func9())
ButtonNO9.place(x=270,y=300) #x=36, y=117

ButtonNO0 = tk.Button(root, bg="Red", width=7, height=3, text="0", font=("Arial",12),command=lambda: func0())
ButtonNO0.place(x=180,y=380) #x=36, y=117

ButtonAdd = tk.Button(root, bg="Red", width=7, height=3, text="+", font=("Arial",12),command=lambda: funcAdd())
ButtonAdd.place(x=360,y=140) #x=36, y=117

ButtonSubtract = tk.Button(root, bg="Red", width=7, height=3, text="-", font=("Arial",12),command=lambda: funcSubtract())
ButtonSubtract.place(x=360,y=220) #x=36, y=117

ButtonMultiply = tk.Button(root, bg="Red", width=7, height=3, text="*", font=("Arial",12),command=lambda: funcMultiply())
ButtonMultiply.place(x=360,y=300) #x=36, y=117

ButtonDivide = tk.Button(root, bg="Red", width=7, height=3, text="/", font=("Arial",12),command=lambda: funcDivide())
ButtonDivide.place(x=360,y=380) #x=36, y=117

ButtonEqual = tk.Button(root, bg="Red", width=7, height=3, text="=", font=("Arial",12),command=lambda: funcEqual())
ButtonEqual.place(x=360,y=540) #x=36, y=117

ButtonDot = tk.Button(root, bg="Red", width=7, height=3, text=".", font=("Arial",12),command=lambda: funcDot())
ButtonDot.place(x=360,y=460) #x=36, y=117

ButtonCE = tk.Button(root, bg="Red", width=7, height=3, text="CE", font=("Arial",12), command=lambda: funcCE())
ButtonCE.place(x=270,y=380) #x=36, y=117

def func1():
    global Calc
    Calc = Calc + "1"
    Screen.config(text=Calc)
def func2():
    global Calc
    Calc = Calc + "2"
    Screen.config(text=Calc)
def func3():
    global Calc
    Calc = Calc + "3"
    Screen.config(text=Calc)
def func4():
    global Calc
    Calc = Calc + "4"
    Screen.config(text=Calc)
def func5():
    global Calc
    Calc = Calc + "5"
    Screen.config(text=Calc)
def func6():
    global Calc
    Calc = Calc + "6"
    Screen.config(text=Calc)
def func7():
    global Calc
    Calc = Calc + "7"
    Screen.config(text=Calc)
def func8():
    global Calc
    Calc = Calc + "8"
    Screen.config(text=Calc)
def func9():
    global Calc
    Calc = Calc + "9"
    Screen.config(text=Calc)
def func0():
    global Calc
    Calc = Calc + "0"
    Screen.config(text=Calc)
def funcAdd():
    global Calc
    Calc = Calc + "+"
    Screen.config(text=Calc)
def funcSubtract():
    global Calc
    Calc = Calc + "-"
    Screen.config(text=Calc)
def funcMultiply():
    global Calc
    Calc = Calc + "*"
    Screen.config(text=Calc)
def funcDivide():
    global Calc
    Calc = Calc + "/"
    Screen.config(text=Calc)
def funcDot():
    global Calc
    Calc = Calc + "."
    Screen.config(text=Calc)
def funcCE():
    global Calc
    Calc = ""
    Screen.config(text=Calc)
def funcEqual():
    GetScreen = str(Screen.cget("text"))
    MathOperation = eval(GetScreen)
    Screen.config(text=MathOperation)
root.mainloop()