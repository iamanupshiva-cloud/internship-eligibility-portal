import streamlit as st
st.set_page_config(
    page_title="Internship Eligibility | NIT Jamshedpur",
    page_icon="🎓",
    layout="centered"
)
st.title("🎓Internship Eligibility Portal")
st.header("National Institute of Technology Jamshedpur")
st.subheader("M.Tech| Batch 2026-2028")
st.write("Enter your academic details to check your Internship eligibility based on the sample criteria.")

st.divider()

st.subheader("Select Company")

company= st.selectbox(
    "Choose a company",
    [
        "Varroc Engineering",
        "Tata cummins",
        "Tata motors",
        "siemens",
        "Schneider Electric",
        "AMD",
        "Intel",
        "NVIDIA"
    ],
    index= None,
    placeholder= "Select a company"
)
if company == "Varroc Engineering":
    min_10=60
    min_12=60
    min_btech=6.0
    min_mtech=6.0

elif company == "Tata cummins":
    min_10=65
    min_12=65
    min_btech=7.5
    min_mtech=7.5

elif company == "Tata motors":
    min_10=60
    min_12=60
    min_btech=6.0
    min_mtech=6.0

else:
    min_10= None
    min_12 = None
    min_btech = None
    min_mtech = None      
st.divider()

st.subheader("Enter Your Academic Details")

class_10 = st.number_input("Class 10 Marks in Percentage ",
                           min_value=0.0, max_value=100.0)
qualification = st.radio(
    "Qualification after Class 10",
    ["Class 12", "Diploma"],
    horizontal= True
)
if qualification == "Class 12":
    class_12 = st.number_input(
        "Class 12 Marks in Percentage",
        min_value=0.0,
        max_value=100.0
    )
else:
    class_12 = st.number_input(
        "Diploma Marks in Percentage",
        min_value=0.0,
        max_value=100.0
    )    
btech = st.number_input("BTech CGPA ",
                        min_value= 0.00, max_value= 10.00)
mtech = st.number_input("MTech CGPA ",
                        min_value= 0.00, max_value= 10.00)
active_backlogs = st.number_input("Number of Active Backlogs ",
                                  min_value =0, step=1)

if st.button("Check Eligibility", type="primary", width="stretch"):
    if company is None:
        st.warning("Please select a company first")
    elif min_10 is None:
        st.warning("Eligibility criteria are currently unavailable.")    
    elif class_10 <min_10:
        st.error("Not eligible due to insufficient Class 10 marks.")
    elif class_12 <min_12:
        st.error(f"Not eligible due to insufficient {qualification} marks.")
    elif active_backlogs >0:
        st.error("Not eligible due to active backlogs.")
    elif btech < min_btech:
        st.error("Not eligible due to insufficient BTech CGPA.")
    elif mtech < min_mtech:
        st.error("Not eligible due to insufficient MTech CGPA.")
    else:
        st.success(f"Congratulations! You are eligible for the Internship at {company}.")
        st.balloons()
















st.divider()
st.caption("Developed by shiva❤️ with love at NIT Jamshedpur")
st.caption("T&P Cell NIT Jamshedpur")
st.caption("Student-developed tool. Verify eligibility with the official recruitment notice.")