import tkinter as tk
from tkinter import messagebox

class FormularioRegistro:
    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Usuario")
        
        # Configuración del tamaño y centrado en pantalla
        ancho_ventana = 350
        alto_ventana = 220
        
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()
        
        pos_x = (ancho_pantalla // 2) - (ancho_ventana // 2)
        pos_y = (alto_pantalla // 2) - (alto_ventana // 2)
        
        self.root.geometry(f"{ancho_ventana}x{alto_ventana}+{pos_x}+{pos_y}")
        self.root.resizable(False, False)
        
        # Estilo general de la ventana
        self.root.configure(bg="#F5F5F7", padx=20, pady=20)
        
        # Construcción de la interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        # Usamos Grid para mantener alineación limpia
        
        # --- Campo: Nombre ---
        lbl_nombre = tk.Label(
            self.root, 
            text="Nombre:", 
            bg="#F5F5F7", 
            font=("Segoe UI", 10)
        )
        lbl_nombre.grid(row=0, column=0, sticky="w", pady=(0, 5))

        self.txt_nombre = tk.Entry(
            self.root, 
            font=("Segoe UI", 10), 
            relief="solid", 
            bd=1
        )
        self.txt_nombre.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 15))

        # --- Campo: Apellido ---
        lbl_apellido = tk.Label(
            self.root, 
            text="Apellido:", 
            bg="#F5F5F7", 
            font=("Segoe UI", 10)
        )
        lbl_apellido.grid(row=2, column=0, sticky="w", pady=(0, 5))

        self.txt_apellido = tk.Entry(
            self.root, 
            font=("Segoe UI", 10), 
            relief="solid", 
            bd=1
        )
        self.txt_apellido.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(0, 20))

        # --- Botón: Confirmar ---
        btn_confirmar = tk.Button(
            self.root, 
            text="Confirmar", 
            command=self.confirmar_registro,
            bg="#007ACC", 
            fg="white", 
            font=("Segoe UI", 9, "bold"),
            bd=0,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        btn_confirmar.grid(row=4, column=0, sticky="e", padx=(0, 5))

        # --- Botón: Cerrar ---
        btn_cerrar = tk.Button(
            self.root, 
            text="Cerrar", 
            command=self.cerrar_ventana,
            bg="#E1E1E1", 
            fg="black", 
            font=("Segoe UI", 9),
            bd=0,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        btn_cerrar.grid(row=4, column=1, sticky="w", padx=(5, 0))

        # Configurar expansión de columnas para ajuste uniforme
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)

    # ==========================================
    #  Lógica de Eventos
    # ==========================================

    def confirmar_registro(self):
        # Limpieza de espacios en blanco
        nombre = self.txt_nombre.get().strip()
        apellido = self.txt_apellido.get().strip()

        # Validación: Verificar que no estén vacíos
        if not nombre or not apellido:
            messagebox.showwarning(
                "Campos Incompletos", 
                "Por favor, complete todos los datos antes de continuar."
            )
            # Foco en el primer campo faltante
            if not nombre:
                self.txt_nombre.focus()
            else:
                self.txt_apellido.focus()
            return

        # Mensaje si pasa la validación
        messagebox.showinfo(
            "Bienvenido", 
            f"Hola {nombre} {apellido}"
        )

    def cerrar_ventana(self):
        # Cierre limpio de la aplicación Tkinter
        self.root.destroy()


# --- Punto de Entrada de la Aplicación ---
if __name__ == "__main__":
    root = tk.Tk()
    app = FormularioRegistro(root)
    root.mainloop()
