# University management system
# OOPs,Functions,list,comprehension,Git&github,Cloud
# to build the frontend
import streamlit as st
# app front page configuration
st.set_page_config(
    page_title = "UMS portal",
    layout = "wide"
)
st.title("University Management")
# create a empty list to store list of collegrs
if "colleges" not in st.session_state:
    st.session_state.colleges = []
# slide bar
menu_choice = st.sidebar.radio(
    "SELECT ACTION",
    (
        "Create College",
        "Add Students",
        "Add Teacher",
        "Display Students",
        "Display Teacher",
        "List Colleges"
    )
)
# This class will add new student and teacher in the college
class college:
    def __init__(self,cname):
        self.cname = cname # store name of the college
        self.students = [] # list of student objects
        self.teachers = [] # list of teacher objects
    def add_student(self,s): # adding the new student in the student list
        self.students.append(s)  
    def add_teacher(self,t): # new teacher will be added into teacher list
        self.teachers.append(t)
class person():
    def __init__(self,branch,name):
        self.branch = branch
        self.name = name
class student(person):
    def __init__(self,rollno,name,branch):
        super().__init__(branch,name)
        self.rollno = rollno
            

class teacher(person):
    def __init__(self,branch,name, subject):
        super().__init__(branch,name)
        self.subject = subject
# finding and returning the college which student selected
def find_college(cname):
    return next((c for c in st.session_state.colleges if c.cname == cname),None)
# create a new College
if menu_choice == "Create College":
    cname = st.text_input("Enter new College")
    if st.button("Create"):
        st.session_state.colleges.append(college(cname))
        st.success(f"{cname} created College succesfully")
elif menu_choice == "Add Students":
    if not st.session_state.colleges:
        st.info("Please insert the college first")
    else:
        clgname = st.selectbox("Choose college",[c.cname for c in st.session_state.colleges])
        roll = st.text_input("Enter your Roll Number")
        sname = st.text_input("Enter Student Name")
        branch = st.text_input("Enter the branch")
        if st.button("ADD STUDENT"):
            if not(roll and sname and branch and clgname):
                st.error("Please enter the all the details")
            else:
                clg = find_college(clgname)
                clg.add_student(student(roll,sname,branch))
                st.success("Student added Susscessfully")
elif menu_choice == "Add Teacher":
    if not st.session_state.colleges:
        st.info("Please insert the college first")
    else:
        clgname = st.selectbox("Choose college",[c.cname for c in st.session_state.colleges])
        subject = st.text_input("Enter your Subject")
        tname = st.text_input("Enter Teacher Name")
        branch = st.text_input("Enter the branch")
        if st.button("ADD TEACHER   "):
            if not(subject and tname and branch and clgname):
                st.error("Please enter the all the details")
            else:
                clg = find_college(clgname)
                clg.add_teacher(teacher(subject,tname,branch))
                st.success("Teacher added Susscessfully")
elif menu_choice == "Display Students":
    clgname = st.selectbox("Choose college",[c.cname for c in st.session_state.colleges])
    clg = find_college(clgname)
    st.subheader(f"List of Students in {clgname}")
    if clg.students:
        for i,s in enumerate(clg.students,1):
            st.write(f"{i} :{s.name}")
    else:
        st.warning("No Student Found")
elif menu_choice == "Display Teacher":
    clgname = st.selectbox("Choose college",[c.cname for c in st.session_state.colleges])
    clg = find_college(clgname)
    st.subheader(f"List of Teachers in {clgname}")
    if clg.teachers:
        for i,t in enumerate(clg.teachers,1):
            st.write(f"{i} :{t.name}")
    else:
        st.warning("No Student Found")
elif menu_choice == "List Colleges":
    if not st.session_state.colleges:
        st.info("Please insert the college first")
    else:
        for i ,c in enumerate(st.session_state.colleges,1):
            st.write(f"{i} : {c.cname}")