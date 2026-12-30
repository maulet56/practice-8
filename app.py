import tkinter as tk
from tkinter import ttk, messagebox
from models import Policy
from config import BASE_RATE


class InsuranceApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Сақтандыру калькуляторы (v1.20)")
        self.root.geometry("420x360")
        self.root.resizable(False, False)

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame,
            text="Сақтандыру калькуляторы",
            font=("Segoe UI", 14, "bold")
        ).pack(pady=(0, 15))

        ttk.Label(frame, text="Сақтандырылушы (Holder):").pack(anchor="w")
        self.holder_entry = ttk.Entry(frame)
        self.holder_entry.pack(fill="x", pady=(2, 10))
        self.holder_entry.insert(0, "Маулет Хамит")

        ttk.Label(frame, text="Жасы (Age):").pack(anchor="w")
        self.age_entry = ttk.Entry(frame)
        self.age_entry.pack(fill="x", pady=(2, 10))
        self.age_entry.insert(0, "20")

        ttk.Label(frame, text="Сақтандыру сомасы, ₸ (Coverage):").pack(anchor="w")
        self.coverage_entry = ttk.Entry(frame)
        self.coverage_entry.pack(fill="x", pady=(2, 10))
        self.coverage_entry.insert(0, "1000000")

        ttk.Label(
            frame,
            text=f"Базалық мөлшерлеме (BASE_RATE): {BASE_RATE}%",
            foreground="gray"
        ).pack(anchor="w", pady=(0, 12))

        ttk.Button(frame, text="Жарнаны есептеу", command=self.calculate).pack(fill="x", pady=5)

        self.result_label = ttk.Label(
            frame,
            text="",
            font=("Segoe UI", 10, "bold"),
            justify="center",
            wraplength=360
        )
        self.result_label.pack(pady=15)

    def calculate(self):
        try:
            holder = self.holder_entry.get()
            age = int(self.age_entry.get())
            coverage = float(self.coverage_entry.get())

            if age <= 0 or coverage <= 0:
                raise ValueError("Жас пен сақтандыру сомасы оң сан болуы керек!")

            policy = Policy(holder=holder, age=age, coverage=coverage)
            premium = policy.premium()
            self.result_label.config(
                text=f"{policy}\nСақтандыру жарнасы: {premium:,.2f} ₸",
                foreground="#1b5e20"
            )
        except ValueError as e:
            messagebox.showerror("Қате", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = InsuranceApp(root)
    root.mainloop()
