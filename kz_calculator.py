import tkinter as tk
from tkinter import ttk, messagebox
import math

def calculate():
    try:
        Sm = float(entry_Sm.get())
        Unom = float(entry_Unom.get())
        Ik_71 = float(entry_Ik71.get())
        tf = float(entry_tf.get())
        jek = float(entry_jek.get())
        Ct = float(entry_Ct.get())

        Im = (Sm / 2) / (math.sqrt(3) * Unom)
        Im_pa = 2 * Im
        sek = Im / jek
        s_min = (Ik_71 * 1000 * math.sqrt(tf)) / Ct  # Перевід кА в А

        Sk_72 = float(entry_Sk72.get())
        Uc_n = float(entry_Ucn.get())
        Uk_perc = float(entry_Uk_perc.get())
        Snom_t = float(entry_Snom_t.get())

        Xc = (Uc_n ** 2) / Sk_72
        Xt_72 = (Uk_perc / 100) * (Uc_n ** 2 / Snom_t)
        X_sigma = Xc + Xt_72
        Ip0_72 = Uc_n / (math.sqrt(3) * X_sigma)

        Rc_n = float(entry_Rcn.get())
        Xc_n = float(entry_Xcn.get())
        Xt_74 = float(entry_Xt74.get())
        knp = float(entry_knp.get())
        Un_n = float(entry_Unn.get())

        X_sh_n = Xc_n + Xt_74
        Z_sh_n = math.sqrt(Rc_n ** 2 + X_sh_n ** 2)

        Z_diysn = Z_sh_n * knp
        I3_k_real = (Un_n * 1000) / (math.sqrt(3) * Z_diysn)

        result_text = (
            f"--- ПРИКЛАД 7.1 ---\n"
            f"Розрахунковий струм (Im): {Im:.2f} А\n"
            f"Економічний переріз (sek): {sek:.2f} мм²\n"
            f"Термічна стійкість (s_min): {s_min:.2f} мм²\n\n"
            f"--- ПРИКЛАД 7.2 ---\n"
            f"Загальний опір: {X_sigma:.2f} Ом\n"
            f"Струм трифазного КЗ: {Ip0_72:.2f} кА\n\n"
            f"--- ПРИКЛАД 7.4 (Норм. режим) ---\n"
            f"Дійсний опір Z: {Z_diysn:.3f} Ом\n"
            f"Дійсний струм КЗ: {I3_k_real:.0f} А"
        )
        messagebox.showinfo("Результати розрахунку", result_text)

    except ValueError:
        messagebox.showerror("Помилка", "Будь ласка, введіть коректні числові дані")


def fill_test_data():
    entry_Sm.insert(0, "1300")
    entry_Unom.insert(0, "10")
    entry_Ik71.insert(0, "2.5")
    entry_tf.insert(0, "2.5")
    entry_jek.insert(0, "1.4")
    entry_Ct.insert(0, "92")

    entry_Sk72.insert(0, "200")
    entry_Ucn.insert(0, "10.5")
    entry_Uk_perc.insert(0, "10.5")
    entry_Snom_t.insert(0, "6.3")

    entry_Rcn.insert(0, "10.65")
    entry_Xcn.insert(0, "24.02")
    entry_Xt74.insert(0, "233")
    entry_knp.insert(0, "0.009")
    entry_Unn.insert(0, "11")


root = tk.Tk()
root.title("Калькулятор КЗ")

main_frame = ttk.Frame(root, padding="10")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

ttk.Label(main_frame, text="Приклад 7.1 (Навантаження Sm, кВА):").grid(row=0, column=0, sticky=tk.W)
entry_Sm = ttk.Entry(main_frame)
entry_Sm.grid(row=0, column=1)

ttk.Label(main_frame, text="Unom (кВ):").grid(row=1, column=0, sticky=tk.W)
entry_Unom = ttk.Entry(main_frame)
entry_Unom.grid(row=1, column=1)

ttk.Label(main_frame, text="Ik (кА):").grid(row=2, column=0, sticky=tk.W)
entry_Ik71 = ttk.Entry(main_frame)
entry_Ik71.grid(row=2, column=1)

ttk.Label(main_frame, text="tf (с):").grid(row=3, column=0, sticky=tk.W)
entry_tf = ttk.Entry(main_frame)
entry_tf.grid(row=3, column=1)

ttk.Label(main_frame, text="j_ek:").grid(row=4, column=0, sticky=tk.W)
entry_jek = ttk.Entry(main_frame)
entry_jek.grid(row=4, column=1)

ttk.Label(main_frame, text="Ct:").grid(row=5, column=0, sticky=tk.W)
entry_Ct = ttk.Entry(main_frame)
entry_Ct.grid(row=5, column=1)

ttk.Label(main_frame, text="--- Приклад 7.2 (Sk, МВА): ---").grid(row=6, column=0, pady=5)
entry_Sk72 = ttk.Entry(main_frame)
entry_Sk72.grid(row=6, column=1)

ttk.Label(main_frame, text="Uc_n (кВ):").grid(row=7, column=0, sticky=tk.W)
entry_Ucn = ttk.Entry(main_frame)
entry_Ucn.grid(row=7, column=1)

ttk.Label(main_frame, text="Uk %:").grid(row=8, column=0, sticky=tk.W)
entry_Uk_perc = ttk.Entry(main_frame)
entry_Uk_perc.grid(row=8, column=1)

ttk.Label(main_frame, text="Snom_t (МВА):").grid(row=9, column=0, sticky=tk.W)
entry_Snom_t = ttk.Entry(main_frame)
entry_Snom_t.grid(row=9, column=1)

ttk.Label(main_frame, text="--- Приклад 7.4 (Rc.н, Ом): ---").grid(row=10, column=0, pady=5)
entry_Rcn = ttk.Entry(main_frame)
entry_Rcn.grid(row=10, column=1)

ttk.Label(main_frame, text="Xc.н (Ом):").grid(row=11, column=0, sticky=tk.W)
entry_Xcn = ttk.Entry(main_frame)
entry_Xcn.grid(row=11, column=1)

ttk.Label(main_frame, text="Xt (Ом):").grid(row=12, column=0, sticky=tk.W)
entry_Xt74 = ttk.Entry(main_frame)
entry_Xt74.grid(row=12, column=1)

ttk.Label(main_frame, text="k_пр:").grid(row=13, column=0, sticky=tk.W)
entry_knp = ttk.Entry(main_frame)
entry_knp.grid(row=13, column=1)

ttk.Label(main_frame, text="Un.н (кВ):").grid(row=14, column=0, sticky=tk.W)
entry_Unn = ttk.Entry(main_frame)
entry_Unn.grid(row=14, column=1)


btn_fill = ttk.Button(main_frame, text="ВСТАВИТИ ДАНІ З ПРИКЛАДУ", command=fill_test_data)
btn_fill.grid(row=15, column=0, pady=10)

btn_calc = ttk.Button(main_frame, text="РОЗРАХУВАТИ", command=calculate)
btn_calc.grid(row=15, column=1, pady=10)

root.mainloop()

































