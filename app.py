import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

# 1. Load Data
@st.cache_data
def load_data():
    return pd.read_csv('student_data.csv')

df = load_data()

# 2. Train Model
X = df[['Attendance', 'Quiz_Score', 'Study_Hours']]
y = df['Performance_Score']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)

# 3. Streamlit Web UI
st.title("🎓 Student Mentoring System")
st.write("Enter student details to predict their performance and get mentoring advice.")

# Input fields for mentor to enter student data
attendance = st.slider("Attendance (%)", 0, 100, 75)
quiz_score = st.slider("Average Quiz Score", 0, 100, 70)
study_hours = st.slider("Weekly Study Hours", 0, 50, 15)

if st.button("Predict Performance & Get Advice"):
    # Make Prediction
    input_data = pd.DataFrame([[attendance, quiz_score, study_hours]], columns=['Attendance', 'Quiz_Score', 'Study_Hours'])
    prediction = model.predict(input_data)[0]
    
    st.subheader(f"Predicted Performance Score: {prediction:.2f}/100")
    
    # Mentoring Advice Logic
    st.markdown("### 💡 Mentoring Advice:")
    if prediction >= 80:
        st.success("Excellent standing! Encourage the student to maintain this consistency and take up advanced topics.")
    elif prediction >= 60:
        st.warning("Average performance. The student is doing okay but needs to focus slightly more on increasing study hours or quiz prep.")
    else:
        st.error("Needs Improvement! Set up a 1-on-1 session. Focus on improving attendance and identifying learning gaps in quizzes.")