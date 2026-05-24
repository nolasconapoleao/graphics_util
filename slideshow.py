import tkinter as tk
import random
from itertools import chain

img_dir = ""
slide_duration = 30000

class Application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)

        self.title("Slideshow")
        self.geometry("1920x1080")
        self.resizable(width=False, height=False)
        self.current_slide = tk.Label(self)
        self.current_slide.pack()
        self.duration_ms = slide_duration

        self.label = tk.Label(self, text="", width=10)
        self.label.pack()
        self.remaining = 0

    def set_image_directory(self, path):
        from pathlib import Path

        jpg_paths = Path(path).glob("*.jpg")
        png_paths = Path(path).glob("*.png")
        image_paths = chain(jpg_paths, png_paths)
        # Resize images when opening
        self.images = list(zip(
            map(lambda p: p.name, image_paths),
            image_paths
        ))

    def open_image(self, img_path):
        from PIL import Image, ImageTk
        img = Image.open(img_path)
        width, height = img.size

        # Calculate new dimensions to preserve aspect ratio
        if width > height:
            new_width = 1900
            new_height = int((new_width / width) * height)
        else:
            new_height = 1000
            new_width = int((new_height / height) * width)

        self.image = ImageTk.PhotoImage(img.resize((new_width, new_height)), Image.Resampling.LANCZOS)

    def display_next_slide(self):
        self.countdown((slide_duration/1000) -1)

        name, self.next_image_path = random.choice(self.images)
        self.open_image(self.next_image_path)

        self.current_slide.config(image=self.image)
        self.title(name)
        self.after(self.duration_ms, self.display_next_slide)

    def start(self):
        self.display_next_slide()

    def countdown(self, remaining = None):
        if remaining is not None:
            self.remaining = remaining

        if self.remaining <= 0:
            self.label.configure(text="time's up!")
            return
        else:
            self.label.configure(text="%d" % self.remaining)
            self.remaining = self.remaining - 1
            self.after(1000, self.countdown)


def main():
    application = Application()
    application.set_image_directory(img_dir)
    application.start()
    application.mainloop()


if __name__ == "__main__":
    import sys
    sys.exit(main())
