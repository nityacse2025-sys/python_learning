from tkinter import *
from time import strftime

# ---------------- WINDOW ----------------
root = Tk()
root.title("Digital Clock by Nitya")
root.geometry("1200x700")
root.configure(bg="#050520")
root.resizable(False, False)

# ---------------- MAIN FRAME ----------------
main_frame = Frame(
    root,
    bg="#050520",
    highlightbackground="#00d9ff",
    highlightthickness=3
)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# ---------------- TITLE ----------------
title = Label(
    main_frame,
    text="MY DIGITAL CLOCK",
    font=("Orbitron", 40, "bold"),
    fg="#ff66ff",
    bg="#050520"
)
title.pack(pady=(40, 10))

# Decorative line
line = Frame(main_frame, bg="#aa00ff", height=3, width=800)
line.pack(pady=10)

# ---------------- CLOCK ----------------
time_label = Label(
    main_frame,
    font=("DS-Digital", 120, "bold"),
    fg="#ffd700",
    bg="#050520"
)
time_label.pack(pady=30)

# ---------------- DATE BOX ----------------
date_frame = Frame(
    main_frame,
    bg="#101040",
    highlightbackground="#aa00ff",
    highlightthickness=2
)
date_frame.pack(pady=20)

date_label = Label(
    date_frame,
    font=("DS-Digital", 40),
    fg="#66ff66",
    bg="#101040",
    padx=30,
    pady=15
)
date_label.pack()

# ---------------- FOOTER ----------------
footer = Label(
    main_frame,
    text="★ DIGITAL CLOCK BY NITYA ★",
    font=("Orbitron", 22, "bold"),
    fg="#ff66cc",
    bg="#050520"
)
footer.pack(side="bottom", pady=40)

# ---------------- FUNCTION ----------------
def update_clock():
    current_time = strftime("%I:%M:%S %p")
    current_date = strftime("%A, %d %B %Y")

    time_label.config(text=current_time)
    date_label.config(text=current_date)

    root.after(1000, update_clock)

update_clock()

root.mainloop()
