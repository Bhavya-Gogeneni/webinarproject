import streamlit as st

st.title("AI Interview Question Generator")

role = st.text_input("Enter Job Role")

if st.button("Generate Questions"):
    if role.strip() == "":
        st.warning("Please enter a job role.")
    else:
        questions = {
            "data analyst": [
                "What is data cleaning?",
                "How do you handle missing values?",
                "Explain supervised vs unsupervised learning.",
                "What tools do you use?",
                "Explain data visualization."
            ],
            "python developer": [
                "What are decorators?",
                "Difference between list and tuple?",
                "Explain OOP in Python.",
                "What is exception handling?",
                "What libraries have you used?"
            ],
            "web developer": [
                "What is HTML, CSS, JS?",
                "What is responsive design?",
                "Explain DOM.",
                "Difference between GET and POST?",
                "What frameworks do you know?"
            ]
        }

        role_lower = role.lower()

        if role_lower in questions:
            st.subheader(f"Interview Questions for {role}")
            for q in questions[role_lower]:
                st.write("- " + q)
        else:
            st.subheader(f"Common Interview Questions")
            st.write("- Tell me about yourself.")
            st.write("- Why should we hire you?")
            st.write("- What are your strengths?")
            st.write("- What are your weaknesses?")
            st.write("- Where do you see yourself in 5 years?")