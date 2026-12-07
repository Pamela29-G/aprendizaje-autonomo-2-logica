import tkinter as tk
from tkinter import messagebox
from logica_servicios import ServicioContrasenas


class AplicacionGeneradorUI:
    """
    Capa de Presentación y conexión con el Portapapeles del Sistema.
    Implementa los 6 casos de uso del diseño funcional.
    """

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Generador Seguro de Contraseñas - UIDE")
        self.root.geometry("470x450")
        self.root.resizable(False, False)
        self.root.configure(padx=20, pady=20)

        self.contrasena_actual = ""
        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        tk.Label(
            self.root,
            text="Generador Seguro de Contraseñas",
            font=("Segoe UI", 14, "bold"),
        ).pack(pady=(0, 15))

        # Caso de uso 1: Configurar longitud
        frame_long = tk.Frame(self.root)
        frame_long.pack(fill="x", pady=5)
        tk.Label(
            frame_long,
            text="Longitud de contraseña (8 - 64):",
            font=("Segoe UI", 10),
        ).pack(side="left")

        self.entry_longitud = tk.Entry(frame_long, width=8, font=("Segoe UI", 10), justify="center")
        self.entry_longitud.insert(0, "16")
        self.entry_longitud.pack(side="right")

        # Caso de uso 2: Seleccionar tipo de caracteres
        frame_opts = tk.LabelFrame(
            self.root, text="Categorías de caracteres", padx=12, pady=10, font=("Segoe UI", 10, "bold")
        )
        frame_opts.pack(fill="x", pady=12)

        self.variables_opciones = {
            "mayusculas": tk.BooleanVar(value=True),
            "minusculas": tk.BooleanVar(value=True),
            "numeros": tk.BooleanVar(value=True),
            "simbolos": tk.BooleanVar(value=True),
        }

        etiquetas = [
            ("mayusculas", "Letras Mayúsculas (A-Z)"),
            ("minusculas", "Letras Minúsculas (a-z)"),
            ("numeros", "Números (0-9)"),
            ("simbolos", "Símbolos Especiales (!@#$...)"),
        ]

        # ESTRUCTURA REPETITIVA (Bucle for): genera dinámicamente las opciones
        for clave, texto in etiquetas:
            tk.Checkbutton(
                frame_opts,
                text=texto,
                variable=self.variables_opciones[clave],
            ).pack(anchor="w")

        # Casos de uso 3 y 6: Generar contraseña / Generar otra contraseña
        self.btn_generar = tk.Button(
            self.root,
            text="Generar Contraseña",
            font=("Segoe UI", 10, "bold"),
            bg="#0b5394",
            fg="white",
            cursor="hand2",
            command=self.ejecutar_generacion,
        )
        self.btn_generar.pack(fill="x", pady=8)

        # Caso de uso 4: Visualizar contraseña
        frame_res = tk.Frame(self.root)
        frame_res.pack(fill="x", pady=10)

        self.entry_resultado = tk.Entry(
            frame_res,
            font=("Consolas", 11, "bold"),
            state="readonly",
            justify="center",
        )
        self.entry_resultado.pack(side="left", fill="x", expand=True, ipady=5)

        # Caso de uso 5: Copiar contraseña al Portapapeles del Sistema
        self.btn_copiar = tk.Button(
            frame_res,
            text="Copiar",
            font=("Segoe UI", 10),
            state="disabled",
            cursor="hand2",
            command=self.copiar_al_portapapeles,
        )
        self.btn_copiar.pack(side="right", padx=(8, 0), ipady=2)

        self.lbl_fortaleza = tk.Label(self.root, text="", font=("Segoe UI", 9, "bold"))
        self.lbl_fortaleza.pack(pady=(4, 0))

        self.lbl_estado = tk.Label(self.root, text="", font=("Segoe UI", 9), fg="#0b5394")
        self.lbl_estado.pack(pady=(4, 0))

    def ejecutar_generacion(self) -> None:
        opciones = {k: v.get() for k, v in self.variables_opciones.items()}
        longitud_str = self.entry_longitud.get().strip()

        exito, resultado, nivel_fortaleza, color_fortaleza = ServicioContrasenas.solicitar_generacion(
            longitud_str, opciones
        )

        # ESTRUCTURA LÓGICA (Condicional): controla las ramas Sí / No del diagrama
        if not exito:
            messagebox.showerror("Error de Validación", resultado)
            self.lbl_fortaleza.config(text="")
            self.lbl_estado.config(text="")
            return

        self.contrasena_actual = resultado
        self.entry_resultado.config(state="normal")
        self.entry_resultado.delete(0, tk.END)
        self.entry_resultado.insert(0, self.contrasena_actual)
        self.entry_resultado.config(state="readonly")

        self.btn_copiar.config(state="normal")
        self.btn_generar.config(text="Generar Otra Contraseña")
        self.lbl_fortaleza.config(text=nivel_fortaleza, fg=color_fortaleza)
        self.lbl_estado.config(text="Contraseña lista. Puede copiarla o generar otra.")

    def copiar_al_portapapeles(self) -> None:
        if self.contrasena_actual:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.contrasena_actual)
            self.root.update()
            self.lbl_estado.config(text="¡Copiada al portapapeles del sistema!")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionGeneradorUI(ventana)
    ventana.mainloop()
