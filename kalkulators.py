from tkinter import*   
from math import*
import tkinter as tk
import numbers
#loga izveide
mansLogs=Tk()
mansLogs.title('Kalkulators')

mansLogs.geometry('570x670')
mansLogs.configure(bg='black')
#===================================================================================================================
def btnClick(number): #ciparu darbība
    current=e.get() #nolasa esošo skaitli
    e.delete(0,END) #nodzēš
    newNumber=str(current)+str(number) #esošajam skaitlis pieskaitīs uzspiestās pogas skaitlim
    e.insert(0,newNumber) # ievieto displejā
    return 0
#===================================================================================================================
def vienads(): #Vienādības zīmes darbība
    global num2
    num2=(float(e.get()))
    result=0
    if mathOp=="+":
        result=num1+num2
    elif mathOp=="-":
        result=num1-num2
    elif mathOp=="*":
        result=num1*num2
    elif mathOp=="/":
        result=num1/num2
    else:
        result=0
    e.delete(0,END)
    e.insert(0,str(result))
    return 0
#===================================================================================================================
def btnCommand (command): #Darbības zīmes strādāšana
    global number
    global mathOp
    global num1
    global num3
    mathOp=command
    num1=(float(e.get()))
    e.delete(0,END)
    return 0
#===================================================================================================================
def Clear(): #Izdzēšanas darbība
    e.delete(0,END)
    num1=0
    mathOp=""
    return 0
#===================================================================================================================
def sq_rt(): #Kvadrāt saknes darbība
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=sqrt(num1)
    e.delete(0,END)
    e.insert(0,num1)
    return 0
#===================================================================================================================
def kvad(): #Kāpināšana kvadrātā
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1= num1 **2
    e.delete(0,END)
    e.insert(0,num1)
    return 0
#===================================================================================================================
def logaritms(): #Log darbība
    global operator
    global num1
    global mathOp
    global num2
    num1=(float(e.get()))
    num1=log(num1)
    e.delete(0, END)
    e.insert(0,str(num1))
    return 0
 #=================================================================================================================== 
def min(): # plus mīnus darbība
    global operator
    global mathOp
    global num1
    num1=-(float(e.get()))
    e.delete(0, END)
    e.insert(0, num1)
    return 0
#===================================================================================================================
e=Entry(mansLogs,width=20,bd=10,font=('Arial black',20), fg='green', bg='purple') #Ievades loga izskats
#=================================================================================================================== visi cipari un darbības zīmes
btn0=Button(mansLogs, text='0', padx='40', pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(0))

btn1=Button(mansLogs,text='1',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(1))
btn2=Button(mansLogs,text='2',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(2))
btn3=Button(mansLogs,text='3',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(3))

btn4=Button(mansLogs,text='4',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(4))
btn5=Button(mansLogs,text='5',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(5))
btn6=Button(mansLogs,text='6',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(6))

btn7=Button(mansLogs,text='7',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(7))
btn8=Button(mansLogs,text='8',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(8))
btn9=Button(mansLogs,text='9',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white', bg='black',command=lambda:btnClick(9))

btnSum=Button(mansLogs,text='+',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange', command=lambda:btnCommand('+'))
btnSub=Button(mansLogs,text='-',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange',command=lambda:btnCommand('-'))
btnEq=Button(mansLogs,text='=', padx='40',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange', command=vienads)
btnDel=Button(mansLogs,text='C',padx='39',pady='20',bd=10,font=('Arial black',20),fg="red",bg='orange', command=Clear)
btnReiz=Button(mansLogs,text='*',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange',command=lambda:btnCommand('*'))
btnZīm=Button(mansLogs,text='+/-',padx='31',pady='20',bd=10,font=('Arial black',20),fg='white', bg='orange', command=min)
btnKāp=Button(mansLogs,text='x²',padx='34.5',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange', command=kvad)
btnKvad=Button(mansLogs,text='√',padx='40',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange', command=sq_rt)
btnDal=Button(mansLogs,text='/',padx='43',pady='20',bd=10,font=('Arial black',20),fg='white',bg='orange',command=lambda:btnCommand('/'))
btnCom=Button(mansLogs,text='log',padx='35',pady='20',bd=10,font=('Arial black',18),fg='white',bg='orange', command=logaritms)
#===================================================================================================================
# Atrašanās vieta
btn0.grid(row=5, column=1)
btnEq.grid(row=5,column=3)
btnZīm.grid(row=5,column=0)
btnCom.grid(row=5,column=2)

btn1.grid(row=4, column=0)
btn2.grid(row=4, column=1)
btn3.grid(row=4, column=2)
btnSum.grid(row=4,column=3)

btn4.grid(row=3, column=0)
btn5.grid(row=3, column=1)
btn6.grid(row=3, column=2)
btnSub.grid(row=3,column=3)

btn7.grid(row=2, column=0)
btn8.grid(row=2, column=1)
btn9.grid(row=2, column=2)
btnReiz.grid(row=2, column=3)

btnDel.grid(row=1, column=0)
btnKvad.grid(row=1,column=2)
btnKāp.grid(row=1,column=1)
btnDal.grid(row=1,column=3)

e.grid(row=0,column=0,columnspan=4)
#===================================================================================================================


mansLogs.mainloop()# Lai strādātu atkārtoti