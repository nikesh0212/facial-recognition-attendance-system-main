from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os, sys, subprocess

# imports from your other modules
from student import Student
from train import Train
from developer import Developer
from face_recognition import Face_Recognition
from aa import Attendance


class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1250x790+0+0")
        self.root.title("FACE RECOGNITION SYSTEM")

        # base path for images
        self.base_path = os.path.dirname(__file__)

        # ========== Top Logo ==========
        logo = Image.open(os.path.join(self.base_path, "photoss", "logo.png"))
        logo = logo.resize((1250, 110), Image.LANCZOS)
        self.logo_img = ImageTk.PhotoImage(logo)
        Label(self.root, image=self.logo_img).place(x=0, y=0, width=1250, height=110)

        # ========== Background ==========
        bg = Image.open(os.path.join(self.base_path, "photoss", "bg.jpeg"))
        bg = bg.resize((1250, 495), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg)
        bg_label = Label(self.root, image=self.bg_img)
        bg_label.place(x=0, y=110, width=1250, height=555)

        # title
        Label(bg_label, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
              font=("times new roman", 25, "bold"), bg="black", fg="white").place(x=0, y=0, width=1250, height=30)

        # ========== Buttons ==========
        # Student
        self._make_button(bg_label, "student.png", (100, 40), "Student Details", self.student_details)

        # Face Recognition
        self._make_button(bg_label, "face.jpeg", (400, 40), "FACE DETECTOR", self.face_recognition, font_size=15)

        # Attendance
        self._make_button(bg_label, "attendance.png", (700, 40), "ATTENDANCE", self.aa)

        # Help Desk
        self._make_button(bg_label, "help.png", (1000, 40), "HELP DESK", self.help_desk)

        # Train Data
        self._make_button(bg_label, "train.png", (100, 290), "TRAIN DATA", self.train_data)

        # Photos
        self._make_button(bg_label, "photo.png", (400, 290), "PHOTOS", self.open_img1)

        # Developer
        self._make_button(bg_label, "developer.png", (700, 290), "DEVELOPER's INFO", self.developer, font_size=15)

        # Exit
        self._make_button(bg_label, "exit.png", (1000, 290), "EXIT", self.Iexit)

    # ========= Helper to create button + label =========
    def _make_button(self, parent, img_file, pos, text, command, font_size=20):
        img = Image.open(os.path.join(self.base_path, "photoss", img_file))
        img = img.resize((200, 200), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)

        # keep reference
        setattr(self, f"btn_img_{img_file}", photo)

        x, y = pos
        Button(parent, image=photo, cursor="hand2", command=command).place(x=x, y=y, width=220, height=220)
        Button(parent, text=text, cursor="hand2", command=command,
               font=("times new roman", font_size, "bold"), bg="white", fg="red").place(x=x, y=y+200, width=220, height=40)

    # ========= Function Buttons =========
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def aa(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def help_desk(self):
        messagebox.showinfo("HELP", "CONTACT\nEmail: saikushal0879@gmail.com\n       prathimanikesh330@gmail.com")

    def Iexit(self):
        if messagebox.askyesno("EXIT", "Do you want to exit \"Face Recognition System\"?"):
            self.root.destroy()

    def open_img1(self):
        if messagebox.askyesno("OPEN PHOTOS", "Do you want to see uploaded photos?"):
            folder_path = os.path.join(os.getcwd(), "data")
            try:
                if sys.platform.startswith("darwin"):   # macOS
                    subprocess.call(["open", folder_path])
                elif os.name == "nt":                  # Windows
                    os.startfile(folder_path)
                elif os.name == "posix":               # Linux
                    subprocess.call(["xdg-open", folder_path])
            except Exception as e:
                messagebox.showerror("Error", f"Could not open folder: {e}")


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
