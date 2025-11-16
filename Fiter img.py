from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk, ImageEnhance, ImageFilter


# ---------- MAIN WINDOW ----------
root = Tk()
root.title("Image Filter App")
root.geometry("900x600")
root.config(bg="white")

img = None
img_display = None


# ---------- OPEN IMAGE ----------
def open_image():
    global img, img_display
    file_path = filedialog.askopenfilename()
    if file_path:
        img = Image.open(file_path)
        show_image(img)


# ---------- DISPLAY IMAGE ----------
def show_image(image):
    global img_display
    image = image.resize((600, 400))
    img_display = ImageTk.PhotoImage(image)
    
    canvas.create_image(300, 200, image=img_display)


# ---------- FILTER FUNCTIONS ----------
def apply_bw():
    if img:
        filtered = img.convert("L")
        show_image(filtered)


def apply_blur():
    if img:
        filtered = img.filter(ImageFilter.BLUR)
        show_image(filtered)


def apply_sharpen():
    if img:
        filtered = img.filter(ImageFilter.SHARPEN)
        show_image(filtered)


def increase_brightness():
    if img:
        enhancer = ImageEnhance.Brightness(img)
        filtered = enhancer.enhance(1.5)
        show_image(filtered)


# ---------- SAVE IMAGE ----------
def save_image():
    if img_display:
        file_path = filedialog.asksaveasfilename(defaultextension=".png")
        if file_path:
            final_image = canvas.postscript(colormode="color")
            img.save(file_path)


# ---------- CANVAS ----------
canvas = Canvas(root, width=600, height=400, bg="lightgray")
canvas.pack(pady=20)


# ---------- BUTTONS ----------
frame = Frame(root, bg="white")
frame.pack()

Button(frame, text="Open Image", width=15, command=open_image).grid(row=0, column=0, padx=5)
Button(frame, text="Black & White", width=15, command=apply_bw).grid(row=0, column=1, padx=5)
Button(frame, text="Blur", width=15, command=apply_blur).grid(row=0, column=2, padx=5)
Button(frame, text="Sharpen", width=15, command=apply_sharpen).grid(row=0, column=3, padx=5)
Button(frame, text="Brighten", width=15, command=increase_brightness).grid(row=0, column=4, padx=5)
Button(frame, text="Save Image", width=15, command=save_image).grid(row=0, column=5, padx=5)

root.mainloop()
