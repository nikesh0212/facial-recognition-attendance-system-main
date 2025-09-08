from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os


class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1400x790+0+0")
        self.root.title("FACE RECOGNITION SYSTEM                                                                                              STUDENT MANAGEMENT SYSTEM(SIR MVIT)")

        #======variables============
        self.var_Branch=StringVar()
        self.var_Year=StringVar()
        self.var_Sem=StringVar()
        self.var_USN=StringVar()
        self.var_Name=StringVar()
        self.var_Section=StringVar()
        self.var_Roll_No=StringVar()
        self.var_Gender=StringVar()
        self.var_DOB=StringVar()
        self.var_Email=StringVar()
        self.var_Phone_No=StringVar()
        self.var_Address=StringVar()
        self.var_Teacher_Name=StringVar()
        







        #logo image
        img=Image.open("photoss/logo.png")
        img=img.resize((1400,110),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=1400,height=110)


        #bg image
        img1=Image.open(r"photoss/bg.jpeg")
        img1=img1.resize((1400,415),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        bg_image=Label(self.root,image=self.photoimg1)
        bg_image.place(x=0,y=0,width=1400,height=715)


        title_lbl=Label(bg_image,text="STUDENT MANAGEMENT SYSTEM",font=("times new roman",35,"bold"),bg="black",fg="white")
        title_lbl.place(x=0,y=450,width=1250,height=15)


        main_frame=Frame(bg_image,bd=2,bg="black")
        main_frame.place(x=0,y=0,width=1300,height=600)


        #left label frame
        Left_frame=LabelFrame(main_frame,bg="white",bd=2,relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",12,"bold"))
        Left_frame.place(x=5,y=5,width=760,height=580)

        img_left=Image.open("photoss/studentdetail.png")
        img_left=img_left.resize((740,130),Image.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=0,y=0,width=740,height=130)


        #current course
        current_course_frame=LabelFrame(Left_frame,bg="white",bd=2,relief=RIDGE,text="CURRENT COURSE INFORMATION",font=("times new roman",12,"bold"))
        current_course_frame.place(x=5,y=135,width=720,height=100)

        #branch
        dep_label=Label(current_course_frame,text="BRANCH",font=("times new roman",12,"bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=10)

        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_Branch,font=("times new roman",12,"bold"),width=20,state="read only")
        dep_combo["values"]=("Select BRANCH","CSE","ISE","AIML","BT","ECE","EEE","ETE","ME","CIVIL")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        #year
        year_label=Label(current_course_frame,text="YEAR",font=("times new roman",12,"bold"),bg="white")
        year_label.grid(row=0,column=2,padx=10)

        year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_Year,font=("times new roman",12,"bold"),width=17,state="read only")
        year_combo["values"]=("Select YEAR","1st","2nd","3rd","4th")
        year_combo.current(0)
        year_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        #semester
        semester_label=Label(current_course_frame,text="SEMESTER",font=("times new roman",12,"bold"),bg="white")
        semester_label.grid(row=1,column=0,padx=10)

        semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_Sem,font=("times new roman",12,"bold"),width=17,state="read only")
        semester_combo["values"]=("Select SEMESTER","1st","2nd","3rd","4th","5th","6th","7th","8th")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)


        #class student information
        class_student_frame=LabelFrame(Left_frame,bg="white",bd=2,relief=RIDGE,text="CLASS STUDENT INFORMATION",font=("times new roman",12,"bold"))
        class_student_frame.place(x=5,y=240,width=720,height=300)

        #usn
        usn_label=Label(class_student_frame,text="STUDENT USN:",font=("times new roman",12,"bold"),bg="white")
        usn_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        usn_entry=ttk.Entry(class_student_frame,textvariable=self.var_USN,width=20,font=("times new roman",12,"bold"))
        usn_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #name
        name_label=Label(class_student_frame,text="STUDENT NAME:",font=("times new roman",12,"bold"),bg="white")
        name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        name_entry=ttk.Entry(class_student_frame,textvariable=self.var_Name,width=20,font=("times new roman",12,"bold"))
        name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #section
        section_label=Label(class_student_frame,text="SECTION:",font=("times new roman",12,"bold"),bg="white")
        section_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)
       
        section_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Section,font=("times new roman",12,"bold"),width=17,state="read only")
        section_combo["values"]=("Select SECTION","A","B","C","D","E")
        section_combo.current(0)
        section_combo.grid(row=1,column=1,padx=10,pady=5,sticky=W)



        #roll number
        roll_no_label=Label(class_student_frame,text="ROLL NUMBER:",font=("times new roman",12,"bold"),bg="white")
        roll_no_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_no_entry=ttk.Entry(class_student_frame,textvariable=self.var_Roll_No,width=20,font=("times new roman",12,"bold"))
        roll_no_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #gender
        
        gender_label=Label(class_student_frame,text="GENDER:",font=("times new roman",12,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        
        gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Gender,font=("times new roman",12,"bold"),width=17,state="read only")
        gender_combo["values"]=("Select GENDER","Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=10,pady=5,sticky=W)


        #dob 
        dob_label=Label(class_student_frame,text="DATE OF BIRTH:",font=("times new roman",12,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        
        dob_entry=ttk.Entry(class_student_frame,textvariable=self.var_DOB,width=20,font=("times new roman",12,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        #email 
        email_label=Label(class_student_frame,text="EMAIL:",font=("times new roman",12,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        
        email_entry=ttk.Entry(class_student_frame,textvariable=self.var_Email,width=20,font=("times new roman",12,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)


        #phone 
        phone_label=Label(class_student_frame,text="PHONE No:",font=("times new roman",12,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)
        
        phone_entry=ttk.Entry(class_student_frame,textvariable=self.var_Phone_No,width=20,font=("times new roman",12,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)


        #Address 
        address_label=Label(class_student_frame,text="ADDRESS:",font=("times new roman",12,"bold"),bg="white")
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)
        
        address_entry=ttk.Entry(class_student_frame,textvariable=self.var_Address,width=20,font=("times new roman",12,"bold"))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)


        #teacher name 
        teacher_name_label=Label(class_student_frame,text="TEACHER NAME:",font=("times new roman",12,"bold"),bg="white")
        teacher_name_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)
        
        teacher_name_entry=ttk.Entry(class_student_frame,textvariable=self.var_Teacher_Name,width=20,font=("times new roman",12,"bold"))
        teacher_name_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

        #radio buttons
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take a photo sample",value="Yes")
        radiobtn1.grid(row=6,column=0)


        radiobtn2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="NO photo sample",value="No")
        radiobtn2.grid(row=6,column=1)

        #button frame
        btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=200,width=715,height=100)

        save_btn=Button(btn_frame,text="Save",command=self.add_data,width=23,font=("times new roman",12,"bold"),bg="red",fg="black")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=23,font=("times new roman",12,"bold"),bg="red",fg="black")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=20,font=("times new roman",12,"bold"),bg="red",fg="black")
        delete_btn.grid(row=0,column=2)


        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=10,font=("times new roman",12,"bold"),bg="red",fg="black")
        reset_btn.grid(row=0,column=3)

        btn_11_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_11_frame.place(x=0,y=235,width=715,height=100)


        photo_sample_btn=Button(btn_11_frame,command=self.generate_data_set,text="Take a photo sample",width=53,font=("times new roman",12,"bold"),bg="red",fg="black")
        photo_sample_btn.grid(row=1,column=0)

        update_photo_sample_btn=Button(btn_11_frame,text="Update photo sample",width=25,font=("times new roman",12,"bold"),bg="red",fg="black")
        update_photo_sample_btn.grid(row=1,column=1)
        

        #Right label frame
        Right_frame=LabelFrame(main_frame,bg="white",bd=2,relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",12,"bold"))
        Right_frame.place(x=780,y=5,width=480,height=580)

        img_right=Image.open("photoss/studentdetail1.png")
        img_right=img_right.resize((450,130),Image.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)

        f_lbl=Label(Right_frame,image=self.photoimg_right)
        f_lbl.place(x=0,y=0,width=450,height=130)

        #================search system=============

        search_frame=LabelFrame(Right_frame,bg="white",bd=2,relief=RIDGE,text="SEARCH SYSTEM",font=("times new roman",12,"bold"))
        search_frame.place(x=5,y=135,width=450,height=70)

        search_label=Label(search_frame,text="Search By:",font=("times new roman",15,"bold"),bg="black",fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        
        
        search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),width=5,state="read only")
        search_combo["values"]=("Select","ROLL_No","PHONE_No",)
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        search_entry=ttk.Entry(search_frame,width=10,font=("times new roman",12,"bold"))
        search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)



        search_btn=Button(search_frame,text="SEARCH",width=7,font=("times new roman",8,"bold"),bg="red",fg="black")
        search_btn.grid(row=0,column=3,padx=4)

        showALL_btn=Button(search_frame,text="SHOW ALL",width=10,font=("times new roman",8,"bold"),bg="red",fg="black")
        showALL_btn.grid(row=0,column=4,padx=4)


        #============table frame==========================
        table_frame=Frame(Right_frame,bg="white",bd=2,relief=RIDGE)
        table_frame.place(x=5,y=210,width=450,height=330)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)


        self.student_table=ttk.Treeview(table_frame,columns=("Branch","Year","Sem","USN","Name","Section","Roll No","Gender","DOB","Email","Phone No","Address","Teacher Name","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("Branch",text="Branch")
        self.student_table.heading("Year",text="Year")
        self.student_table.heading("Sem",text="Semester")
        self.student_table.heading("USN",text="USN")
        self.student_table.heading("Name",text="Name")
        self.student_table.heading("Section",text="Section")
        self.student_table.heading("Roll No",text="Roll No")
        self.student_table.heading("Gender",text="Gender")
        self.student_table.heading("DOB",text="DOB")
        self.student_table.heading("Email",text="Email")
        self.student_table.heading("Phone No",text="Phone No")
        self.student_table.heading("Address",text="Address")
        self.student_table.heading("Teacher Name",text="Teacher Name")
        self.student_table.heading("Photo",text="Photo Sample")
        self.student_table["show"]="headings"

        self.student_table.column("Branch",width=100)
        self.student_table.column("Year",width=100)
        self.student_table.column("Sem",width=100)
        self.student_table.column("USN",width=100)
        self.student_table.column("Name",width=100)
        self.student_table.column("Section",width=100)
        self.student_table.column("Roll No",width=100)
        self.student_table.column("Gender",width=100)
        self.student_table.column("DOB",width=100)
        self.student_table.column("Email",width=100)
        self.student_table.column("Phone No",width=100)
        self.student_table.column("Address",width=100)
        self.student_table.column("Teacher Name",width=100)
        self.student_table.column("Photo",width=100)

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

    #=====================function declaration=================
    def add_data(self):
        if self.var_Branch.get()=="Select BRANCH" or self.var_Name.get()=="" or self.var_USN.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Nikesh@02",database="face_recogniser")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                            self.var_Branch.get(),
                                                                                                            self.var_Year.get(),
                                                                                                            self.var_Sem.get(),
                                                                                                            self.var_USN.get(),
                                                                                                            self.var_Name.get(),
                                                                                                            self.var_Section.get(),
                                                                                                            self.var_Roll_No.get(),
                                                                                                            self.var_Gender.get(),
                                                                                                            self.var_DOB.get(),
                                                                                                            self.var_Email.get(),
                                                                                                            self.var_Phone_No.get(),
                                                                                                            self.var_Address.get(),
                                                                                                            self.var_Teacher_Name.get(),
                                                                                                            self.var_radio1.get()
                                                                                                            
                                                                                                        ))
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added Successfully",parent=self.root)
            except EXCEPTION as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)


    #===========================fetch data================
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Nikesh@02",database="face_recogniser")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    #==========get cursor===========
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]


        self.var_Branch.set(data[0]),
        self.var_Year.set(data[1]),
        self.var_Sem.set(data[2]),
        self.var_USN.set(data[3]),
        self.var_Name.set(data[4]),
        self.var_Section.set(data[5]),
        self.var_Roll_No.set(data[6]),
        self.var_Gender.set(data[7]),
        self.var_DOB.set(data[8]),
        self.var_Email.set(data[9]),
        self.var_Phone_No.set(data[10]),
        self.var_Address.set(data[11]),
        self.var_Teacher_Name.set(data[12]),
        self.var_radio1.set(data[14])

    #update funcTion
    def update_data(self):
        if self.var_Branch.get()=="Select BRANCH" or self.var_Name.get()=="" or self.var_USN.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("UPDATE","Do you want to update student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Nikesh@02",database="face_recogniser")
                    my_cursor=conn.cursor()
                    my_cursor.execute("update student set Branch=%s,Year=%s,Sem=%s,Name=%s,Section=%s,Roll_No=%s,Gender=%s,DOB=%s,Email=%s,Phone_No=%s,Address=%s,Teacher_Name=%s,Photo=%s where USN=%s",(
                                                                                                                                                                                        self.var_Branch.get(),
                                                                                                                                                                                        self.var_Year.get(),
                                                                                                                                                                                        self.var_Sem.get(),
                                                                                                                                                                                        self.var_Name.get(),
                                                                                                                                                                                        self.var_Section.get(),
                                                                                                                                                                                        self.var_Roll_No.get(),
                                                                                                                                                                                        self.var_Gender.get(),
                                                                                                                                                                                        self.var_DOB.get(),
                                                                                                                                                                                        self.var_Email.get(),
                                                                                                                                                                                        self.var_Phone_No.get(),
                                                                                                                                                                                        self.var_Address.get(),
                                                                                                                                                                                        self.var_Teacher_Name.get(),
                                                                                                                                                                                        self.var_radio1.get(),
                                                                                                                                                                                        self.var_USN.get()
                                                                                                                                                                                        
                                                                                                                                                                                    
                                                                                                                                                                                    ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("SUCCESS","Student details updated sucessfully",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("ERROR",f"Due To:{str(es)}",parent=self.root)


    #delete function
    def delete_data(self):
        if self.var_USN.get()=="":
            messagebox.showerror("ERROR","Student id must be required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student Delete page","Do you want to delete the student",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Nikesh@02",database="face_recogniser")
                    my_cursor=conn.cursor()
                    sql="delete from student where USN=%s"
                    val=(self.var_USN.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","Sucessfully deleted student details",parent=self.root)
            except Exception as es:
                messagebox.showerror("ERROR",f"Due To:{str(es)}",parent=self.root)

    #reset
    def reset_data(self):
        self.var_Branch.set("Select BRANCH")
        self.var_Year.set("Select YEAR")
        self.var_Sem.set("Select SEMESTER")
        self.var_USN.set("")
        self.var_Name.set("")
        self.var_Section.set("Select SECTION")
        self.var_Roll_No.set("")
        self.var_Gender.set("Select GENDER")
        self.var_DOB.set("")
        self.var_Email.set("")
        self.var_Phone_No.set("")
        self.var_Teacher_Name.set("")
        self.var_radio1.set("")
        self.var_Address.set("")


    #===============generate data set  or take photo sample=================
    def generate_data_set(self):
        if self.var_Branch.get()=="Select BRANCH" or self.var_Name.get()=="" or self.var_USN.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Nikesh@02",database="face_recogniser")
                my_cursor=conn.cursor()
                my_cursor.execute("Select * from student")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                my_cursor.execute("update student set Branch=%s,Year=%s,Sem=%s,Name=%s,Section=%s,Roll_No=%s,Gender=%s,DOB=%s,Email=%s,Phone_No=%s,Address=%s,Teacher_Name=%s,Photo=%s where USN=%s",(
                                                                                                                                                                                        self.var_Branch.get(),
                                                                                                                                                                                        self.var_Year.get(),
                                                                                                                                                                                        self.var_Sem.get(),
                                                                                                                                                                                        self.var_Name.get(),
                                                                                                                                                                                        self.var_Section.get(),
                                                                                                                                                                                        self.var_Roll_No.get(),
                                                                                                                                                                                        self.var_Gender.get(),
                                                                                                                                                                                        self.var_DOB.get(),
                                                                                                                                                                                        self.var_Email.get(),
                                                                                                                                                                                        self.var_Phone_No.get(),
                                                                                                                                                                                        self.var_Address.get(),
                                                                                                                                                                                        self.var_Teacher_Name.get(),
                                                                                                                                                                                        self.var_radio1.get(),
                                                                                                                                                                                        self.var_USN.get()==id+1
                                                                                                                                                                                        
                                                                                                                                                                                    
                                                                                                                                                                                    ))
                
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()
                
            #================Load predefined data on face frontals from open cv===========

                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")


                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    #scaling factor=1.3
                    #minimum neighbour=5
                    for (x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id+=1
                        face=cv2.resize(face_cropped(my_frame),(450,450))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        file_name_path="data/user."+str(id)+"."+str(img_id)+".jpeg"
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("Cropped Face",face)

                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("RESULT","Generating data sets completed!!!")
            except Exception as es:
                messagebox.showerror("ERROR",f"Due To:{str(es)}",parent=self.root)           
            


if __name__=="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()
