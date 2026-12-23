import customtkinter as ctk
import random


ctk.set_appearance_mode("dark")
# ctk.set_default_color_theme("gold")
ctk.set_default_color_theme("dark-blue")

window = ctk.CTk()
window.title("Password Generator by mitsasdi20")

def on_select(value):
     ctk.set_appearance_mode(value)


segmented = ctk.CTkSegmentedButton(
    window,
    values=["Dark", "Light"],
    command=on_select
)
segmented.set("Dark")
segmented.grid(row=100, column=1, padx=5 ,pady=5, sticky="s")


# --------------------------------------------------------------------------------------------------------------------#
#           Password Generator
#           Password Generator
# --------------------------------------------------------------------------------------------------------------------#


# - - - - - Backened - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - #
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()<>.?/:;[{}]€"

levels = {"Low": lower + upper, "Medium": lower + upper + digits, "Strong":lower + upper + digits + symbols}
ALPHABET = levels["Strong"]

def generate():
    chars = levels[difficulty_seg.get()]
    password = ""
    for i in range(int(sl_len.get())):
        password += random.choice(chars)
    ent_pass.delete(0, "end")
    ent_pass.insert(0, password)

def caesar(text, shift):
    result = ""
    shift = int(shift)
    for a in text:
        result += ALPHABET[(ALPHABET.index(a) + shift) % len(ALPHABET)]
    return result

def encrypt():
    ent_enc.delete(0, "end")
    ent_enc.insert(0, caesar(ent_pass.get(), sl_KEY.get()))

def decrypt():
    encrypted_password = ent_enc.get()
    ent_pass.delete(0, "end")
    ent_pass.insert(0, caesar(encrypted_password, -sl_KEY.get()))

def clear():
    ent_enc.delete(0, "end")
    ent_enc.configure(placeholder_text="Your Encrypted Password will appear here")
    ent_pass.delete(0, "end")
    ent_pass.configure(placeholder_text="Your Password will appear here")

def copy():
    window.clipboard_clear()
    window.clipboard_append(ent_pass.get())


# - - - - - - - - - - Fronted - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - #
Title = ctk.CTkLabel(
    window,
    text="Password Generator",
    font=("Impact", 40),
)
Title.grid(row=1, column=1, sticky="n")

# - - - - - - - - - - - - - - Frame - - - - - - - - - - - - - - - #
frame = ctk.CTkFrame(window, width=400, height=450)

frame.grid(row=2, column=1, pady=10, padx=10)
#-----------------------------------------------------------------#

sl_KEY = ctk.CTkSlider(
    frame,
    from_=1,
    to=23,
    number_of_steps=22,
    command=lambda value: lbl_KEY.configure(text=f"KEY: {int(value)}")
)
sl_KEY.grid(row=2, column=1, padx=10, pady=10)
sl_KEY.set(3)


lbl_KEY = ctk.CTkLabel(
    frame,
    text=f'KEY: 3',
)
lbl_KEY.grid(row=2, column=0, padx=10, pady=10)


lbl_len = ctk.CTkLabel(
    frame,
    text="Length: 16"
)
lbl_len.grid(row=1, column=0, padx=10, pady=10)

#--------
sl_len = ctk.CTkSlider(
    frame,
    from_=10,
    to=32,
    number_of_steps=22,
    command=lambda value: lbl_len.configure(text=f"Length: {int(value)}")
)
sl_len.grid(row=1, column=1, padx=10, pady=10)
sl_len.set(16)
#-----------

difficulty_seg = ctk.CTkSegmentedButton(
    frame,
    values=list(levels),
)
difficulty_seg.set("Medium")
difficulty_seg.grid(row=0, column=1, pady=10)

lbl_pass = ctk.CTkLabel(
    frame,
    text="Password"
)
lbl_pass.grid(row=4, column=0, padx=10, pady=10)

ent_pass = ctk.CTkEntry(
    frame,
    placeholder_text="Your Password will appear here",
    width=250,
) #width=192
ent_pass.grid(row=4, column=1, padx=10, pady=10)

lbl_enc = ctk.CTkLabel(
    frame,
    text="Encrypted"
)
lbl_enc.grid(row=5, column=0, padx=10, pady=10)

ent_enc = ctk.CTkEntry(
    frame,
    placeholder_text="Your Encrypted Password will appear here",
    width=250,
)
ent_enc.grid(row=5, column=1, padx=10, pady=10)

# - - - - - - - - - - - - - - Buttons - - - - - - - - - - - - - - #
btn_Encrypt = ctk.CTkButton(
    window,
    text="Encrypt",
    command=encrypt,
)
btn_Encrypt.grid(row=6, column=1, pady=5)

btn_decrypt = ctk.CTkButton(
    window,
    text="Decrypt",
    command=decrypt,
)
btn_decrypt.grid(row=7, column=1, pady=5)

btn_gen = ctk.CTkButton(
    window,
    text="Generate",
    fg_color= "#0000FF",
    hover_color= "#0000A3",
    command=generate,
)
btn_gen.grid(row=8, column=1, pady=5)

btn_clear = ctk.CTkButton(
    window,
    text="Clear",
    command=clear,
)
btn_clear.grid(row=9, column=1, pady=5)

btn_copy = ctk.CTkButton(
    window,
    text="Copy",
    command=copy,
)
btn_copy.grid(row=10, column=1, pady=5)

# --------------------------------------------------------------------------------------------------------------------#
window.resizable(False, False)
window.geometry("370x550")
window.mainloop()
