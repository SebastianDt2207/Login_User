import tkinter as tk
from tkinter import ttk, messagebox

from usuario import Usuario


class VentanaLogin:
    """Ventana principal de la interfaz."""

    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.raiz.title("Sistema de Login")
        self.raiz.geometry("420x300")

        # Variables que guardan lo que se escribe en las cajas de texto
        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        """Crea y centra los controles de la ventana."""
        # Contenedor centrado horizontal y verticalmente dentro de la ventana
        contenedor = ttk.Frame(self.raiz)
        contenedor.pack(expand=True)

        titulo = ttk.Label(
            contenedor,
            text="INICIO DE SESIÓN",
            font=("Arial", 16, "bold")
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(contenedor, text="Correo Electrónico:").grid(
            row=1, column=0, padx=(0, 10), pady=10, sticky="e"
        )
        self.txt_correo = ttk.Entry(contenedor,
            textvariable=self.var_correo,
            width=28
        )
        self.txt_correo.grid(row=1, column=1, pady=10)

        ttk.Label(contenedor, text="Contraseña:").grid(
            row=2, column=0, padx=(0, 10), pady=10, sticky="e"
        )
        self.txt_contra = ttk.Entry(
            contenedor,
            textvariable=self.var_contra,
            show="*",
            width=28
        )
        self.txt_contra.grid(row=2, column=1, pady=10)

        boton = ttk.Button(contenedor, text="Ingresar", command=self.intentar_ingreso)
        boton.grid(row=3, column=0, columnspan=2, pady=(20, 0))

    def intentar_ingreso(self) -> None:
        """Toma los datos escritos, valida mediante Usuario y muestra el resultado."""
        correo = self.var_correo.get()
        contra = self.var_contra.get()

        if not correo.strip() or not contra.strip():
            messagebox.showwarning("Aviso", "Completa todos los campos")
            return

        try:
            usuario = Usuario(correo, contra)
            usuario.correo = correo  # Validar el correo
            usuario.contrasenia = contra  # Validar la contraseña
            messagebox.showinfo("Datos capturados", f"Ingresó:\n{usuario}")
        except ValueError as error:
            messagebox.showerror("Error de validación", str(error))


if __name__ == "__main__":
    ventana = tk.Tk()
    app = VentanaLogin(ventana)
    ventana.mainloop()