import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

def Search():
    data = pd.read_csv("students_dataset_final.csv")
    df= pd.DataFrame(data)
    st.header("Welcome to PK school Syetmes")
    Search= st.selectbox("Search by:",["Student ID","Student Name"])
    if Search == "Student Name":
        name = st.text_input("Student Name Here: ",placeholder="farhan")
        std = df[df["Name"] == name.title()]
        submit = st.button("Seach")
        if not std.empty:
            if submit:
                st.write(std)
                stud = std.iloc[0]
                col1,col2 = st.columns(2)
                with col1:
                    st.image("images.png")
                with col2:
                    st.text(f"""    ID:  {stud["Student ID"]}
                Name:  {stud["Name"]}
                Father Name:  {stud["Father Name"]}
                Class:  {stud["Class"]}
                Total Marks: {stud["Total Marks"]}
                Grade:  {stud["Overall Grade"]}""")
                da = std.iloc[:,4:10].iloc[0]             
                st.write(da)
                b = std.iloc[:,4:9].iloc[0]
                st.bar_chart(b)
       
    elif Search == "Student ID":
        Id = st.text_input("Enter Student ID: ",placeholder="stu045")
        std = df[df["Student ID"] == Id.upper()]
        submit = st.button("Seach")
        if not std.empty:
            if submit:
                st.write(std)
                stud = std.iloc[0]
                col1,col2 = st.columns(2)
                with col1:
                    st.image("images.png")
                with col2:
                    st.text(f"""    ID:  {stud["Student ID"]}
                Name:  {stud["Name"]}
                Father Name:  {stud["Father Name"]}
                Class:  {stud["Class"]}
                Total Marks: {stud["Total Marks"]}
                Grade:  {stud["Overall Grade"]}""")
                da = std.iloc[:,4:10].iloc[0]             
                st.write(da)
                b = std.iloc[:,4:9].iloc[0]
                st.bar_chart(b)
    else:
        st.error("No Student Record Were Found")

          
def home():
    data = pd.read_csv("students_dataset_final.csv")
    class_group =data.groupby("Class")
    st.header("Welcome to PK school Syetmes")
    class_u = data.Class.unique()
    total_m =[int(class_group.get_group(i)["Total Marks"].sum()) for i in class_u]

   
    st.write("Top Five Student of PK School")
    st.write(data.nlargest(5,"Total Marks"))
    st.write("Top Weakest Five Student of PK School")
    st.write(data.nsmallest(5,"Total Marks"))
    st.write("Top Student of Each Class")
    st.write(data.loc[class_group["Total Marks"].idxmax()])
    st.write("Class wise Marks Comparision")
    st.write(pd.DataFrame([total_m],columns= class_u,))
    class_W =pd.DataFrame([total_m],columns= class_u)
    st.bar_chart(class_W.transpose())
    
    subjects = data.columns[4:9]
    melted = data.melt(id_vars='Class', value_vars=subjects, 
                    var_name='Subject', value_name='Score')
    agg = melted.groupby(['Class','Subject'])['Score'].mean().reset_index()

    fig, ax = plt.subplots(figsize=(10,6))
    sns.barplot(data=agg, x='Subject', y='Score', hue='Class', ax=ax)
    ax.set_title('Average Score per Subject by Class')

    st.pyplot(fig)


    classes = data["Class"].unique()
    sel = st.selectbox("Show Student by Class",["Select Class","6th","7th","8th","9th","10th"])
    
    if sel == "Select Class":
        pass
    elif sel == "6th":
        six = class_group.get_group("6th")
        st.subheader(f"Total Student in Class are {len(six)}")
        st.write(class_group.get_group("6th"))
        st.write("Top Five Stundent")
        st.write(class_group.get_group("6th").nlargest(5, "Total Marks"))
        top_5 = class_group.get_group("6th").nlargest(5, "Total Marks")
        st.bar_chart(top_5[["Name","Total Marks"]].set_index("Name"))
        st.write("top Five Weakeset Student")
        st.write(class_group.get_group("6th").nsmallest(5, "Total Marks"))
        bottom_5 =class_group.get_group("6th").nsmallest(5, "Total Marks")
        st.bar_chart(bottom_5[["Name","Total Marks"]].set_index("Name"))
        st.write("Fail Student")
        st.write(six[six["Overall Grade"] == "F"])
        st.write("Grade wise Chart")
        st.bar_chart(six["Overall Grade"].value_counts())

        st.write("Class Statistic View")
        st.write(class_group.get_group("6th").describe())
        # st.bar_chart(class_group.get_group("6th").describe())
        st.write("Table Subject and Average Marks")
        st.table(class_group.get_group("6th").describe().loc["mean"])
        st.write("Chart Subject and Average Marks")
        st.bar_chart(class_group.get_group("6th").describe().loc["mean"])

    elif sel == "7th":
        seven = class_group.get_group("7th")
        st.subheader(f"Total student in Class are{len(seven)}")
        st.write(class_group.get_group("7th"))
        st.write("Top Five Stundent")
        st.write(class_group.get_group("7th").nlargest(5, "Total Marks"))
        top_5 = class_group.get_group("7th").nlargest(5, "Total Marks")
        st.bar_chart(top_5[["Name","Total Marks"]].set_index("Name"))
        st.write("5 Weakeset Student")
        bottom_5 =class_group.get_group("7th").nsmallest(5, "Total Marks")
        st.write(class_group.get_group("7th").nsmallest(5, "Total Marks"))
        st.bar_chart(bottom_5[["Name","Total Marks"]].set_index("Name"))

        st.write("Fail Student")
        st.write(seven[seven["Overall Grade"] == "F"])
        st.write("Grade wise Chart")
        st.bar_chart(seven["Overall Grade"].value_counts())

        st.write("Class Statistic View")
        st.write(class_group.get_group("7th").describe())
        st.write("Table Subject and Average Marks")
        st.table(class_group.get_group("7th").describe().loc["mean"])
        st.write("Chart Subject and Average Marks")
        st.bar_chart(class_group.get_group("7th").describe().loc["mean"])
        st.bar_chart(class_group.get_group("7th").describe())
    
    elif sel == "8th":
        eight = class_group.get_group("8th")
        st.subheader(f"Total student in Class are {len(eight)}")
        st.write(class_group.get_group("8th"))
        st.write("Top Five Stundent")
        top_5 = class_group.get_group("8th").nlargest(5, "Total Marks")
        st.write(class_group.get_group("8th").nlargest(5, "Total Marks"))
        st.bar_chart(top_5[["Name","Total Marks"]].set_index("Name"))
        st.write("5 Weakeset Student")
        bottom_5 = class_group.get_group("8th").nsmallest(5, "Total Marks")
        st.write(class_group.get_group("8th").nsmallest(5, "Total Marks"))
        st.bar_chart(bottom_5[["Name","Total Marks"]].set_index("Name"))
        st.write("Fail Student")
        st.write(eight[eight["Overall Grade"] == "F"])
        st.write("Grade wise Chart")
        st.bar_chart(eight["Overall Grade"].value_counts())
        st.write("Class Statistic View")
        st.write(class_group.get_group("8th").describe())
        st.write("Table Subject and Average Marks")
        st.table(class_group.get_group("8th").describe().loc["mean"])
        st.write("Chart Subject and Average Marks")
        st.bar_chart(class_group.get_group("8th").describe().loc["mean"])
        st.bar_chart(class_group.get_group("8th").describe())
    
    elif sel == "9th":
        nine = class_group.get_group("9th")
        st.subheader(f"Total student in Class are {len(nine)}")
        st.write(class_group.get_group("9th"))
        st.write("Top Five Stundent")
        st.write(class_group.get_group("9th").nlargest(5, "Total Marks"))
        top_5 = class_group.get_group("9th").nlargest(5, "Total Marks")
        st.bar_chart(top_5[["Name","Total Marks"]].set_index("Name"))
        st.write("5 Weakeset Student")
        bottom_5 = class_group.get_group("9th").nsmallest(5, "Total Marks")
        st.write(class_group.get_group("9th").nsmallest(5, "Total Marks"))
        st.bar_chart(bottom_5[["Name","Total Marks"]].set_index("Name"))
        st.write("Fail Student")
        st.write(nine[nine["Overall Grade"] == "F"])
        st.write("Grade wise Chart")
        st.bar_chart(nine["Overall Grade"].value_counts())
        st.write("Class Statistic View")
        st.write(class_group.get_group("9th").describe())
        st.write("Table Subject and Average Marks")
        st.table(class_group.get_group("9th").describe().loc["mean"])
        st.write("Chart Subject and Average Marks")
        st.bar_chart(class_group.get_group("9th").describe().loc["mean"])
       

    elif sel == "10th":
        ten = class_group.get_group("10th")
        st.subheader(f"Total student in Class are {len(ten)}")
        st.write(class_group.get_group("10th"))
        st.write("Top Five Stundent")
        st.write(class_group.get_group("10th").nlargest(5, "Total Marks"))
        top_5 = class_group.get_group("10th").nlargest(5, "Total Marks")
        st.bar_chart(top_5[["Name","Total Marks"]].set_index("Name"))
        st.write("5 Weakeset Student")
        st.write(class_group.get_group("10th").nsmallest(5, "Total Marks"))
        bottom_5 = class_group.get_group("10th").nsmallest(5, "Total Marks")
        st.write(class_group.get_group("10th").nsmallest(5, "Total Marks"))
        st.bar_chart(class_group.get_group("10th").describe())
        st.write("Fail Student")
        st.write(ten[ten["Overall Grade"] == "F"])
        st.write("Grade wise Chart")
        st.bar_chart(ten["Overall Grade"].value_counts())
        st.write("Class Statistic View")
        st.write("Table Subject and Average Marks")
        st.table(class_group.get_group("10th").describe().loc["mean"])
        st.write("Chart Subject and Average Marks")
        st.bar_chart(class_group.get_group("10th").describe().loc["mean"])
        st.bar_chart(class_group.get_group("10th").describe())
    else:
        st.write("Select Class to View Student")


    
    # df = pd.DataFrame(data)
    # df_d = pd.DataFrame(df.describe())
    # st.write(df_d)
    # st.bar_chart(df_d)


def update():
    data= pd.read_csv("students_dataset_final.csv")
    df = pd.DataFrame(data)
    name = st.text_input("Enter Student Name: ", placeholder= "farhan")
    if name: 
        std = df[df["Name"]==name.title()]
        st.success("Student found")
        st.write(std)
        if not std.empty:
            with st.form("update_form"):
                std_name = st.text_input("Enter Student Name: ",placeholder= "ali")
                std_Father_Name = st.text_input("Enter Student Father Name: ",placeholder="imran")
                std_Class =st.text_input("Enter Student Class",placeholder="9th")
                std_Mathematics_Marks =st.number_input("Enter Math Marks",0,100)
                std_English_Marks =st.number_input("Enter English Marks",0,100)
                std_Science_Marks =st.number_input("Enter Science Marks",0,100)
                std_Urdu_Marks =st.number_input("Enter Urdu Marks",0,100)
                std_Social_Studies_Marks =st.number_input("Enter Social Studies Marks",0,100)

                submit = st.form_submit_button("Submit")
                if submit:
                    total = std_English_Marks + std_Social_Studies_Marks + std_Mathematics_Marks +std_Science_Marks +std_Urdu_Marks
                    avergae = total / 5 
                    index = df[df["Name"] == name.title()].index
                    df.loc[index, "Name"] = std_name.capitalize()
                    df.loc[index,"Father Name"] =std_Father_Name.title()
                    df.loc[index,"Class"] = std_Class
                    df.loc[index, "Mathematics Marks"] = std_Mathematics_Marks
                    df.loc[index, "English Marks"] =std_English_Marks
                    df.loc[index, "Science Marks"] = std_Science_Marks
                    df.loc[index, "Urdu Marks"] = std_Urdu_Marks
                    df.loc[index, "Social Studies Marks"] = std_Social_Studies_Marks
                    df.loc[index,"Total Marks"] = total
                    df.loc[index, "Average Marks"] = avergae
                    if avergae >= 90:
                        grade = "A"
                    elif avergae >=70 and avergae < 90:
                        grade ="B"
                    elif avergae >=60 and avergae < 70:
                        grade = "C"
                    elif avergae >= 50 and avergae < 60:
                        grade = "D"
                    else:
                        grade = "F"
                    df.loc[index, "Overall Grade"] = grade
                    
                    df.to_csv("students_dataset_final.csv", index=False)
                    st.success("Updated successfully!")
        else:
            st.error("Student not found")

def Add_Student():
    data = pd.read_csv("students_dataset_final.csv")
    df= pd.DataFrame(data)
    with st.form("Add_student"):
        st.header("Add Student Information  ")
        std_name = st.text_input("Enter Student Name: ",placeholder="ayoub")
        std_Father_Name = st.text_input("Enter Student Father Name: ",placeholder= "ali")
        std_Class =st.text_input("Enter Student Class",placeholder= "7th")
        std_Mathematics_Marks =st.number_input("Enter Math Marks",0,100)
        std_English_Marks =st.number_input("Enter English Marks",0,100)
        std_Science_Marks =st.number_input("Enter Science Marks",0,100)
        std_Urdu_Marks =st.number_input("Enter Urdu Marks",0,100)
        std_Social_Studies_Marks =st.number_input("Enter Social Studies Marks",0,100)

        submit = st.form_submit_button("Submit")
        if submit:
            total = std_English_Marks + std_Social_Studies_Marks + std_Mathematics_Marks +std_Science_Marks +std_Urdu_Marks
            avergae = total / 5 
            index = len(df)
            df.loc[index, "Student ID"] = f"STU0{index+1}"
            df.loc[index, "Name"] = std_name.capitalize()
            df.loc[index,"Father Name"] =std_Father_Name.title()
            df.loc[index,"Class"] = std_Class
            df.loc[index, "Mathematics Marks"] = std_Mathematics_Marks
            df.loc[index, "English Marks"] =std_English_Marks
            df.loc[index, "Science Marks"] = std_Science_Marks
            df.loc[index, "Urdu Marks"] = std_Urdu_Marks
            df.loc[index, "Social Studies Marks"] = std_Social_Studies_Marks
            df.loc[index,"Total Marks"] = total
            df.loc[index, "Average Marks"] = avergae
            if avergae >= 90:
                grade = "A"
            elif avergae >=70 and avergae < 90:
                grade ="B"
            elif avergae >=60 and avergae < 70:
                grade = "C"
            elif avergae >= 50 and avergae < 60:
                grade = "D"
            else:
                grade = "F"
            df.loc[index, "Overall Grade"] = grade
            
            df.to_csv("students_dataset_final.csv", index=False)
            st.success("Added successfully!")

def delete():
    st.subheader("Welcome to PK School System")
    st.write("Delete any Student Record")
    data = pd.read_csv("students_dataset_final.csv")
    sel = st.selectbox("Delete by",["select","Delete by ID","Delete by Name"])
    if sel == "Delete by ID":
        ID = st.text_input("Enetr Student ID",placeholder="stu031")
        std = data[data["Student ID"] ==ID.upper()]
        ind = data[data["Student ID"] ==ID.upper()].index
        sub = st.button("Sreach")
        if not std.empty:
            if sub:
                st.write(std)
                stud = std.iloc[0]
                col1 , col2 = st.columns(2)
                with col1:
                    st.image("images.png")
                with col2:
                        st.text(f"""    ID:  {stud["Student ID"]}
                Name:  {stud["Name"]}
                Father Name:  {stud["Father Name"]}
                Class:  {stud["Class"]}
                Total Marks: {stud["Total Marks"]}
                Grade:  {stud["Overall Grade"]}""")
                da = std.iloc[:,4:10].iloc[0]             
                st.write(da)
                b = std.iloc[:,4:9].iloc[0]
                st.bar_chart(b)
            if not std.empty:
                sub1 = st.checkbox("Delete Student")
                if sub1:
                    stud = std.iloc[0]
                    std.to_csv(stud["Name"]+".csv", index= False)
                    data = data.drop(ind)
                    data.to_csv("students_dataset_final.csv",index=False)
                    st.success("Student Deleted")


    elif sel == "Delete by Name":
        name = st.text_input("Enetr Student name",placeholder="farhan")
        std = data[data["Name"] ==name.title()]
        ind = data[data["Name"] ==name.title()].index
        sub = st.button("Sreach")
        if not std.empty:
            if sub:
                st.write(std)
                stud = std.iloc[0]
                col1 , col2 = st.columns(2)
                with col1:
                    st.image("images.png")
                with col2:
                        st.text(f"""    ID:  {stud["Student ID"]}
                Name:  {stud["Name"]}
                Father Name:  {stud["Father Name"]}
                Class:  {stud["Class"]}
                Total Marks: {stud["Total Marks"]}
                Grade:  {stud["Overall Grade"]}""")
                da = std.iloc[:,4:10].iloc[0]             
                st.write(da)
                b = std.iloc[:,4:9].iloc[0]
                st.bar_chart(b)
          
            if not std.empty:
                sub1 = st.checkbox("Delete Student")
                if sub1:
                    stud = std.iloc[0]
                    std.to_csv(stud["Name"]+".csv", index= False)
                    data = data.drop(ind)
                    data.to_csv("students_dataset_final.csv",index=False)
                    st.success("Student Deleted")
     


delete_page = st.Page(delete,title="Delete",icon="❌")
home_page = st.Page(home, title="Home", icon="🏠")
search_page = st.Page(Search, title="Search Student", icon="🔍")
Update1 =st.Page(update, title="Update Student" ,icon = "🧑")
Add_Std = st.Page(Add_Student, title="Add Student" ,icon= "👨‍🎓")
pg = st.navigation([home_page, search_page, Update1, Add_Std,delete_page])
pg.run()








