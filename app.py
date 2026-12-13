
import streamlit as st

st.set_page_config(
    page_title="Attendance Calculator",
    page_icon="📚"
)

st.title("📚 Student Attendance Calculator")
st.write("Calculate your attendance percentage.")

name = st.text_input("Enter Student Name")

total = st.number_input(
    "Total Classes Held",
    min_value=1,
    value=100,
    step=1
)

attended = st.number_input(
    "Classes Attended",
    min_value=0,
    max_value=int(total),
    value=75,
    step=1
)

if st.button("Calculate Attendance"):

    if name.strip() == "":
        st.error("Please enter your name.")

    else:
        percentage = (attended / total) * 100

        st.subheader("Attendance Report")
        st.write("Student:", name)
        st.write("Total Classes:", total)
        st.write("Classes Attended:", attended)
        st.write(
            f"Attendance: {percentage:.2f}%"
        )

        if percentage >= 75:
            st.success("Eligible for Examination!")
        else:
            st.error("Not Eligible for Examination!")

        st.progress(int(percentage))
