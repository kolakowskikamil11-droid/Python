import tkinter as tk

def depositar():


    depo_page = tk.Toplevel(menu)
    depo_page.geometry("700x500")

    menu.withdraw()

    close_window(depo_page) # Botón de cerrar

    texto = tk.Label(depo_page, text="DIME CUANTOS QUIERES DEPOSISTAR:", font=("Verdana", 20, "bold"))
    texto.place(x=50, y=50)

    in_dinero= tk.Entry(depo_page,font=("Verdana", 25, "bold"))
    in_dinero.place(x=50, y=100)

    def enter(_):
        global prestado
        global saldo

        try:
            dinero = int(in_dinero.get())
            if dinero >= prestado:
                sobra = dinero - prestado
                prestado = 0
                saldo += sobra
            elif dinero < prestado:
                prestado -= dinero

            pres.config(text=f"DEBES: {prestado}")
            cant.config(text=f"SALDO: {saldo}")

            depo_page.destroy()
            menu.deiconify()

        except Exception as e:
            print(e)

    in_dinero.bind("<Return>", enter)

def retirar():

    ret_page= tk.Toplevel(menu)
    ret_page.geometry("700x500")

    menu.withdraw()

    close_window(ret_page)
    texto = tk.Label(ret_page, text="DIME CUANTO QUIERES REITIRAR:", font=("Verdana", 20, "bold"))
    texto.place(x=50, y=50)

    in_dinero = tk.Entry(ret_page, font=("Verdana", 25, "bold"))
    in_dinero.place(x=50, y=100)

    def out(_):
        global saldo
        dinero = int(in_dinero.get())
        try:
            if saldo >= dinero:
                saldo -= dinero
                cant.config(text=f"SALDO: {saldo}$",)

                ret_page.destroy()
                menu.deiconify()
            else :
                error = tk.Label(ret_page,text=f"Tu no tinenes ese dinero",font=("Verdana", 25, "bold"))
                error.place(x=50, y=160)

        except Exception as e:
            print(e)

    in_dinero.bind("<Return>", out)

def prestamo():
    prest_page = tk.Toplevel(menu)
    prest_page.geometry("700x500")

    menu.withdraw()

    close_window(prest_page)
    prest_text = tk.Label(prest_page,text="DIME EL PRESTMO QUE QUIERES REALIZAR:", font=("Verdana",20,"bold"))
    prest_text.place(x=10, y=50)

    pedir_prestamo = tk.Entry(prest_page,font=("Verdana", 25, "bold"))
    pedir_prestamo.place(x=50, y=100)

    def renting(_):
        global saldo
        global prestado
        dinero = int(pedir_prestamo.get())
        print(dinero)
        try:
            if dinero >= 0 :
                saldo += dinero
                prestado += dinero

                cant.config(text=f"SALDO : {saldo}$")
                pres.config(text=f"DEBES {prestado}$")

                prest_page.destroy()
                menu.deiconify()

        except Exception as e:
            print(e)

    pedir_prestamo.bind("<Return>", renting)



def close_window(frame):

    close_page = tk.Button(frame, text="Close X", font=("Verdana", 20, "bold"),
                           command=lambda: [menu.deiconify(),frame.destroy()])
    close_page.place(relx=0.7, rely=0.5)










menu = tk.Tk()
menu.geometry("700x500")
menu.title("CUENTA BANCARIA")
saldo , prestado = 1300 , 0


# Menú principal

cant = tk.Label(menu, text=f"SALDO : {saldo}$", font=("Arial", 25, "bold"))
cant.place(x=100, y=100)

pres = tk.Label(menu,text=f"DEBES {prestado}$",font=("Arial", 25, "bold"))
pres.place(x=400, y=100)

# Botones del menu

dep = tk.Button(
    menu, text="1-DEPOSITAR",font=("Arial", 10, "bold"),width=18,command=depositar,anchor="w")
dep.place(x=100, y=150)

ret = tk.Button(menu, text="2-RETIRAR",font=("Arial", 10, "bold"),width=18,command=retirar,anchor="w")
ret.place(x=100, y=200)

rent = tk.Button(menu,text= "4-PEDIR PRESTAMO",font=("Arial",10,"bold"),width=18,command=prestamo,anchor="w")
rent.place(x=100, y=250)

sal = tk.Button(menu, text="3-Salir",font=("Arial", 10, "bold"),width=18,command=menu.destroy,anchor="w")
sal.place(x=100, y=300)

menu.mainloop()




