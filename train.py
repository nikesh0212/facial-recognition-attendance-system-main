from tkinter import*
from tkinter import ttk
from PIL import Image
from PIL import ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np
import glob


class Train:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1400x790+0+0")
        self.root.title("face Recognition System")
        

        img_top=Image.open("photoss/logo.png")
        img_top=img_top.resize((1400,110),Image.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=0,width=1400,height=110)

        title_lbl=Label(self.root,text="TRAIN DATA SET",font=("times new roman",35,"bold"),bg="black",fg="white")
        title_lbl.place(x=0,y=115,width=1400,height=45)

        img_bottom1=Image.open("photoss/bg.jpeg")
        img_bottom1=img_bottom1.resize((1400,725),Image.LANCZOS)
        self.photoimg_bottom1=ImageTk.PhotoImage(img_bottom1)

        f_lbl=Label(self.root,image=self.photoimg_bottom1)
        f_lbl.place(x=0,y=160,width=1400,height=725)


        # button
        img_train_data=Image.open("photoss/traindata.jpeg")
        img_train_data=img_train_data.resize((300,300),Image.LANCZOS)
        self.photoimg_train_data=ImageTk.PhotoImage(img_train_data)

        b1=Button(self.root,image=self.photoimg_train_data,cursor="hand2",command=self.train_classifier)
        b1.place(x=550,y=253,width=300,height=300)


        b1_1=Button(self.root,text="TRAIN DATA",command=self.train_classifier,cursor="hand2",font=("times new roman",30,"bold"),bg="white",fg="red")
        b1_1.place(x=550,y=553,width=300,height=40)
        
        
    def train_classifier(self):
            data_dir = (r"data")  # Transfering photo from data File
            path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
            faces=[]
            ids=[]

            for image in path:
                
                img=Image.open(image).convert('L') #gray scale image
                imageNp=np.array(img,'uint8')
                id=int(os.path.split(image)[1].split('.')[1].split(',')[0])

                faces.append(imageNp)
                ids.append(id)
                cv2.imshow("Training",imageNp)
                cv2.waitKey(1)==13
            ids=np.array(ids)

            # ========================== Train the classifier And save=====================
            clf=cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces,ids)
            clf.write("classifier.xml")
            clf.save("classifier.save")
            cv2.destroyAllWindows()
            messagebox.showinfo("Result","Training datasets completed!!")


if __name__ =="__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop()