import tkinter as tk

def depositar():
    # Creamos  la venta de depositar
    depo = tk.Toplevel(menu)
    depo.geometry("700x500")

    # Oculatamos la ventana prinicipal
    menu.withdraw()
    # Widget
    texto = tk.Label(depo, text="Dime cuanto quieres depositar:", font=("Verdana", 25, "bold"))
    texto.place(x=50, y=50)
    # Introduccir tu dinero
    in_dinero= tk.Entry(depo,font=("Verdana", 25, "bold"))
    in_dinero.place(x=50, y=100)

    def enter(value):
        try :
            global saldo
            saldo += int(in_dinero.get())

            cant.config(text=f"Saldo : {saldo}$",)
            depo.destroy()
            menu.deiconify()

        except Exception :
            pass

    in_dinero.bind("<Return>", enter)


def retirar():

    retorno= tk.Toplevel(menu)
    retorno.geometry("700x500")

    menu.withdraw()

    texto = tk.Label(retorno, text="Dime cuanto quieres retirar:", font=("Verdana", 25, "bold"))
    texto.place(x=50, y=50)

    in_dinero = tk.Entry(retorno, font=("Verdana", 25, "bold"))
    in_dinero.place(x=50, y=100)

    def out(value):
        try:
            global saldo
            saldo -= int(in_dinero.get())
            cant.config(text=f"Saldo : {saldo}$",)

            retorno.destroy()
            menu.deiconify()

        except Exception :
            pass


    in_dinero.bind("<Return>", out)

def salir():
    menu.destroy()


menu = tk.Tk()
menu.geometry("700x500")
menu.title("Banco")

saldo = 1300

cant = tk.Label(menu, text=f"Saldo : {saldo}$", font=("Arial", 25, "bold"))
cant.place(x=100, y=100)

dep = tk.Button(
    menu, text="1-Depositar",
    font=("Arial", 10, "bold"),
    width=18,
    height=2,
    command=depositar,
    anchor="w"
)
dep.place(x=100, y=150)

ret = tk.Button(
    menu, text="2-Retirar",
    font=("Arial", 10, "bold"),
    width=18,
    height=2,
    command=retirar,
    anchor="w"
)
ret.place(x=100, y=200)

sal = tk.Button(
    menu, text="3-Salir",
    font=("Arial", 10, "bold"),
    width=18,
    height=2,
    command=salir,
    anchor="w"
)
sal.place(x=100, y=250)

menu.mainloop()




