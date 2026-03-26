import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        self._build_display()
        self._build_buttons()

    def _build_display(self):
        frame = tk.Frame(self.root, bg="#1e1e2e", pady=10, padx=10)
        frame.pack(fill="x")

        self.history_var = tk.StringVar(value="")
        tk.Label(
            frame,
            textvariable=self.history_var,
            font=("Segoe UI", 12),
            bg="#1e1e2e",
            fg="#6c7086",
            anchor="e",
        ).pack(fill="x", padx=5)

        tk.Label(
            frame,
            textvariable=self.display_var,
            font=("Segoe UI", 36, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
            anchor="e",
        ).pack(fill="x", padx=5)

    def _build_buttons(self):
        frame = tk.Frame(self.root, bg="#1e1e2e", padx=10, pady=5)
        frame.pack()

        buttons = [
            [("C", "clear"), ("%", "%"), ("⌫", "backspace"), ("÷", "/")],
            [("7", "7"), ("8", "8"), ("9", "9"), ("×", "*")],
            [("4", "4"), ("5", "5"), ("6", "6"), ("−", "-")],
            [("1", "1"), ("2", "2"), ("3", "3"), ("+", "+")],
            [("±", "negate"), ("0", "0"), (".", "."), ("=", "=")],
        ]

        for row_idx, row in enumerate(buttons):
            for col_idx, (label, value) in enumerate(row):
                is_operator = value in "/+-*="
                is_clear = value in ("clear", "backspace")

                if value == "=":
                    bg = "#89b4fa"
                    fg = "#1e1e2e"
                elif is_operator:
                    bg = "#313244"
                    fg = "#89b4fa"
                elif is_clear:
                    bg = "#313244"
                    fg = "#f38ba8"
                else:
                    bg = "#45475a"
                    fg = "#cdd6f4"

                btn = tk.Button(
                    frame,
                    text=label,
                    font=("Segoe UI", 18),
                    width=4,
                    height=2,
                    bg=bg,
                    fg=fg,
                    activebackground="#585b70",
                    activeforeground=fg,
                    relief="flat",
                    cursor="hand2",
                    command=lambda v=value: self._on_press(v),
                )
                btn.grid(row=row_idx, column=col_idx, padx=4, pady=4)

    def _on_press(self, value):
        if value == "clear":
            self.expression = ""
            self.history_var.set("")
            self.display_var.set("0")

        elif value == "backspace":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression if self.expression else "0")

        elif value == "negate":
            try:
                result = str(-float(self.expression))
                result = result.rstrip("0").rstrip(".")
                self.expression = result
                self.display_var.set(self.expression)
            except (ValueError, TypeError):
                pass

        elif value == "%":
            try:
                result = str(float(self.expression) / 100)
                result = result.rstrip("0").rstrip(".")
                self.expression = result
                self.display_var.set(self.expression)
            except (ValueError, TypeError):
                pass

        elif value == "=":
            try:
                self.history_var.set(self.expression + " =")
                result = eval(self.expression)
                if isinstance(result, float):
                    result = round(result, 10)
                    formatted = f"{result:g}"
                else:
                    formatted = str(result)
                self.expression = formatted
                self.display_var.set(formatted)
            except Exception:
                self.display_var.set("Помилка")
                self.expression = ""

        else:
            if value in "+-*/" and self.expression and self.expression[-1] in "+-*/":
                self.expression = self.expression[:-1]
            self.expression += value
            self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
