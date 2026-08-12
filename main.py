#importando tkinter
from tkinter import *
from tkinter import ttk

#cores
black = "#000000"
rosa = "#cf007b"
rosaClaro = "#ff76c7"
white = "#ffffff"
azul = "#abd4ff"
azulEscuro = "#2e93ff"

janela =Tk()
janela.title("Calculadora")
janela.geometry("245x320")

#Frames
frame_tela = Frame(janela, width=245, height=50, bg=rosaClaro)
frame_tela.grid(row=0, column=0)

frame_corpo = Frame(janela, width=245, height=270, bg=black)
frame_corpo.grid(row=1, column=0)

#Label
valor_texto = StringVar()
 
app_label = Label(frame_tela, width=16, height=2, relief=FLAT, anchor="e", textvariable=valor_texto, bg=rosaClaro, fg=black, font=('Ivy 18'), padx=7)
app_label.place(x=0, y=0)

#Variável todos valores que vai receber os valores digitados
todos_valores = ''

#Função
def entrar_valores(event):

    global todos_valores

    todos_valores = todos_valores + str(event)

    #Valor na tela
    valor_texto.set(todos_valores)

#Função para calcular
def calcular():
    global todos_valores
    resultado = eval(todos_valores)
    print(resultado)

    todos_valores = str(resultado)
    valor_texto.set(todos_valores)

#Função para limpar tela
def limpar_tela():
    global todos_valores
    todos_valores = ''
    valor_texto.set('')


#Botões
#1° FILEIRA
b_C = Button(frame_corpo, command=lambda: limpar_tela(), text="C", width=11, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_C.place(x=2, y=2)

b_porcent = Button(frame_corpo, command=lambda: entrar_valores('%'), text="%", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_porcent.place(x=123, y=2)

b_div = Button(frame_corpo, command=lambda: entrar_valores('/'), text="/", width=5, height=2, bg=rosaClaro, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_div.place(x=184, y=2)

#2° FILEIRA
b_7 = Button(frame_corpo, command=lambda: entrar_valores("7"), text="7", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_7.place(x=2, y=56)

b_8 = Button(frame_corpo, command=lambda: entrar_valores("8"), text="8", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_8.place(x=62, y=56)

b_9 = Button(frame_corpo, command=lambda: entrar_valores("9"), text="9", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_9.place(x=123, y=56)

b_mult = Button(frame_corpo, command=lambda: entrar_valores('*'), text="*", width=5, height=2, bg=rosaClaro, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_mult.place(x=184, y=56)

#3° FILEIRA
b_4 = Button(frame_corpo, command=lambda: entrar_valores("4"), text="4", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_4.place(x=2, y=110)

b_5 = Button(frame_corpo, command=lambda: entrar_valores("5"), text="5", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_5.place(x=62, y=110)

b_6 = Button(frame_corpo, command=lambda: entrar_valores("6"), text="6", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_6.place(x=123, y=110)

b_sub = Button(frame_corpo, command=lambda: entrar_valores('-'), text="-", width=5, height=2, bg=rosaClaro, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_sub.place(x=184, y=110)

#4° FILEIRA
b_1 = Button(frame_corpo, command=lambda: entrar_valores("1"), text="1", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_1.place(x=2, y=164)

b_2 = Button(frame_corpo, command=lambda: entrar_valores("2"), text="2", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_2.place(x=62, y=164)

b_3 = Button(frame_corpo, command=lambda: entrar_valores("3"), text="3", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_3.place(x=123, y=164)

b_plus = Button(frame_corpo, command=lambda: entrar_valores('+'), text="+", width=5, height=2, bg=rosaClaro, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_plus.place(x=184, y=164)

#5° FILEIRA
b_0 = Button(frame_corpo, command=lambda: entrar_valores("0"), text="0", width=11, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_0.place(x=2, y=218)

b_virgula = Button(frame_corpo, command=lambda: entrar_valores("."), text=".", width=5, height=2, bg=rosa, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN, cursor="hand2")
b_virgula.place(x=123, y=218)

b_igual = Button(frame_corpo, command=lambda: calcular(),  text="=", width=5, height=2, bg=azulEscuro, fg=black, font=('Ivy 13 bold'), relief=RAISED, overrelief=SUNKEN)
b_igual.place(x=184, y=218)


janela.mainloop()
