from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox


class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1400x790+0+0")
        self.root.title("Face Recognition System")



        #logo image
        img=Image.open(r"photoss/logo.png")
        img=img.resize((1250,110),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=1250,height=110)


        #bg image
        img1=Image.open(r"photoss/bg.jpeg")
        img1=img1.resize((1400,715),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        bg_image=Label(self.root,image=self.photoimg1)
        bg_image.place(x=0,y=110,width=1400,height=715)


        main_frame=Frame(bg_image,bd=2,bg="white")
        main_frame.place(x=150,y=100,width=1000,height=280)

        #left label frame
        Left_frame=LabelFrame(main_frame,bg="white",bd=2,relief=GROOVE,text="DEVELOPER's INFORMATION",font=("times new roman",20,"bold"),fg="black")
        Left_frame.place(x=0,y=0,width=1000,height=280)

        #heading
        sai_label=Label(Left_frame,text="NAME\t\t USN \t\tEMAIL",font=("times new roman",25,"bold"),bg="white",fg="black")
        sai_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        #Sai kushal
        sai_label=Label(Left_frame,text="SAI KUSHAL R\t\t1MV22CS126\tsaikushal0879@gmail.com",font=("times new roman",20,"bold"),bg="white",fg="black")
        sai_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        #Nikesh
        nik_label=Label(Left_frame,text="NIKESH GOWDA D\t1MV22CS108\tpratimanikesh330@gmail.com",font=("times new roman",20,"bold"),bg="white",fg="black")
        nik_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        #murthy
        mur_label=Label(Left_frame,text="MURTHY S ANIHOLA\t1MV22CS103\tmurthy28anihola@gmail.com",font=("times new roman",20,"bold"),bg="white",fg="black")
        mur_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        #parinith
        pari_label=Label(Left_frame,text="PARINITH GOWDA K\t1MV22CS115\tparinithgowda99@gmail.com",font=("times new roman",20,"bold"),bg="white",fg="black")
        pari_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)






        




if __name__ =="__main__":
    root=Tk()
    obj=Developer(root)
    root.mainloop()