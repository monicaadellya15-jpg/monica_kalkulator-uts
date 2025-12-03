import tkinter as tk

def tombol_click(item):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(item))

def tombol_clear():
    entry.delete(0, tk.END)

def tombol_hitung():
    try:
        hasil = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(hasil))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

window = tk.Tk()
window.title("Kalkulator Monica")
window.geometry('300x400')

entry = tk.Entry(window, width=16, font=('Arial', 24), bd=4, relief='ridge', justify='right')
entry.grid(row=0, column=0, columnspan=4)

tombol_list = [
    '7', '8', '9', '+',
    '4', '5', '6', '-',
    '1', '2', '3', '*',
    'C', '0', '=', '/'
]

row = 1
col = 0
for tombol in tombol_list:
    if tombol == 'C':
        action = tombol_clear
    elif tombol == '=':
        action = tombol_hitung
    else:
        action = lambda x=tombol: tombol_click(x)
    tk.Button(window, text=tombol, width=5, height=2, font=('Arial', 18), command=action).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

window.mainloop()