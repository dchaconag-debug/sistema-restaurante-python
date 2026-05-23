import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import ttkbootstrap as tb

class AppRestaurante:
    def __init__(sistema, root):
        sistema.totalcierre = 0
        sistema.root = root
        sistema.root.title("SaborSoft")
        sistema.root.geometry("1000x700")
        sistema.precios = {
            "Mojarra": 15000, "Churrasco": 30000, "Minipaisa": 18000, "Lomo": 35000,
            "Cuchuco": 12000, "Sopa de maíz": 10000, "Mondongo": 15000,
            "Hamburguesa": 20000, "Pizza": 25000, "Hot Dog": 15000,
            "Gaseosa": 5000, "Jugo natural": 7000, "Agua mineral": 4000,
            "Ensalada Mini": 9000, "Ensalada Super": 14000, "Ensalada Jumbo": 22000,
            "Mojarra para gringos": 600000, "Smirnoff para gringos": 65000, "Langosta para gringos": 750000
        }

        # Configurar sistema
        sistema.style = tb.Style(theme="flatly")
        sistema.configurar_estilos()

        # Variables
        sistema.total = 0
        sistema.order_items = []

        # Crear widgets
        sistema.crear_widgets()

    def configurar_estilos(sistema):
        sistema.style.configure("TNotebook", padding=5)
        sistema.style.configure("TFrame", padding=10)
        sistema.style.configure("TButton", font=("Arial", 10, "bold"), padding=6)

    def crear_widgets(sistema):
        main_frame = ttk.Frame(sistema.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        sistema.notebook = ttk.Notebook(main_frame)
        sistema.notebook.pack(fill=tk.X, pady=10)

        categories = ["Almuerzos", "Sopas", "Comida rápida", "Bebidas", "Ensaladas de fruta", "Menú gringo"]
        productos = [
            ["Mojarra", "Churrasco", "Minipaisa", "Lomo"],
            ["Cuchuco", "Sopa de maíz", "Mondongo"],
            ["Hamburguesa", "Pizza", "Hot Dog"],
            ["Gaseosa", "Jugo natural", "Agua mineral"],
            ["Ensalada Mini", "Ensalada Super", "Ensalada Jumbo"],
            ["Mojarra para gringos", "Smirnoff para gringos", "Langosta para gringos"]
        ]

        for cat, prods in zip(categories, productos):
            frame = ttk.Frame(sistema.notebook)
            sistema.notebook.add(frame, text=cat)
            sistema.añadir_productos(frame, prods)

        order_frame = ttk.Frame(main_frame)
        order_frame.pack(fill=tk.BOTH, expand=True)

        sistema.order_list = tb.ScrolledText(order_frame, height=8, font=("Arial", 10))
        sistema.order_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        control_frame = ttk.Frame(order_frame)
        control_frame.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Label(control_frame, text="TOTAL:", font=("Arial", 12, "bold")).pack(pady=5)
        sistema.total_label = ttk.Label(control_frame, text="$0.00", font=("Arial", 14, "bold"))
        sistema.total_label.pack(pady=5)

        buttons = [("Enviar", sistema.enviar_orden), ("Facturar", sistema.hacer_factura), ("Anular", sistema.borrar_orden), ("Cierre de Caja", sistema.cerrar_caja)]
        for text, command in buttons:
            btn = ttk.Button(control_frame, text=text, command=command)
            btn.pack(fill=tk.X, pady=2)

    def añadir_productos(sistema, frame, productos):
        for producto in productos:
            row = ttk.Frame(frame)
            row.pack(fill=tk.X, pady=5)
            ttk.Label(row, text=producto, width=20).pack(side=tk.LEFT)
            spinbox = ttk.Spinbox(row, from_=1, to=10, width=5)
            spinbox.pack(side=tk.LEFT, padx=10)
            ttk.Button(row, text="Agregar", command=lambda p=producto, s=spinbox: sistema.añadir_orden(p, s)).pack(side=tk.LEFT)

    def añadir_orden(sistema, producto, spinbox):
        quantity = spinbox.get()
        if quantity.isdigit() and int(quantity) > 0:
            price = sistema.precios.get(producto, 0)
            total_item = int(quantity) * price
            sistema.order_items.append((producto, quantity, total_item))
            sistema.order_list.insert(tk.END, f"{producto} x{quantity} - ${total_item}\n")
            sistema.total += total_item
            sistema.total_label.config(text=f"${sistema.total:.2f}")
            spinbox.delete(0, tk.END)
            spinbox.insert(0, "1")

    def enviar_orden(sistema):
        messagebox.showinfo("Orden Enviada", "La orden ha sido enviada a cocina")

    def hacer_factura(sistema):
        try:
            with open("contador_factura.txt", "r") as f:
                consecutivo = int(f.read().strip()) + 1
        except FileNotFoundError:
            consecutivo = 1


        fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        sistema.totalcierre += sistema.total

        with open(f"factura_{consecutivo}.txt", "w") as factura:
            factura.write(f"Fecha y Hora: {fecha_hora}\n")
            factura.write(f"Factura N° {consecutivo}\n")
            factura.write(f"Total a pagar: ${sistema.total:.2f}\n")

        with open("contador_factura.txt", "w") as f:
            f.write(str(consecutivo))

        sistema.borrar_orden()
        messagebox.showinfo(f"FacturacionN#{consecutivo}", "Pedido facturado correctamente!")

    def borrar_orden(sistema):
        sistema.order_list.delete("1.0", tk.END)
        sistema.total = 0
        sistema.total_label.config(text="$0.00")
        sistema.order_items = []

    def cerrar_caja(sistema):
        messagebox.showinfo("Cierre de Caja", f"Caja cerrada\nTotal facturado: ${sistema.totalcierre:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppRestaurante(root)
    root.mainloop()