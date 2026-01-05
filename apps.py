import streamlit as st
import pickle

model=pickle.load(open('model.pkl'),"rb")

st.title("Churn app")

customerID=st.text_input("CutomerID")
gender=st.selectbox("Gender",["Male","Female"])
tenure=st.slider("tenure",0,72,12)
SeniorCitizen=st.selectbox("SeniorCitizen",['0','1'])
partner=st.selectbox("Partner",["Yes","No"])
dependents=st.selectbox("Dependents",["Yes","No"])
phoneservice=st.selectbox("PhoneService",["Yes","No"])
multiplelines=st.selectbox("MultipleLines",["No Phone","No","Yes"])
internetservice=st.selectbox("InternetService",["DSL","Fiber optic"])
onlinesecurity=st.selectbox("OnlineSecurity",["Yes","No"])
onlineBackup=st.selectbox("OnlineBackup",["Yes","No"])
deviceprotection=st.selectbox("DeviceProtection",["Yes","No"])
techsupport=st.selectbox("TechSupport",["Yes","No"])
streamingtv=st.selectbox("StreamingTV",["Yes","NO"])
streamingmovies=st.selectbox("StreamingMovies",["Yes","No"])
contract=st.selectbox("Contract",["Month-to-Month","One Year","Two Year"])
paperlessbilling=st.selectbox("PaperLessBilling",["Yes","No"])
paymentmethod=st.selectbox("PaymentMethod",["Electronic check","Mailed check","Bank transfer (automatic)","Credit card (automatic)"])
monthlycharges=number_input("MonthlyCharges")
totalcharges=number_input("TotalCharges")

if st.button("Predict"):
    input_df=pd.DataFrame([[CustomerID,gender,tenure,SeniorCitizen,partner,dependents,phoneservice,multiplelines,internetservice,onlinesecurity,onlinebackup,
                            deviceprotection,techsupport,streamingtv,streamingmovies,contract,paperlessbilling,paymentmethod,monthlycharges,totalcharges]].
                            columns["CustomerID","gender","tenure","SeniorCitizen","Partner","Dependents","PhoneService","MultipleLines","InternetService","OnlineSecurity",
                            "OnlineBackup","DeviceProtection","TechSupport","StreamingTV","StreamingMovies","Contract","PaperLessBilling","PaymentMethod","MonthlyCharges",
                            "TotalCharges"])
    prediction=model.predict(input_df)
    st.write('Churn' if prediction[0]==1 else "Not Likely to Churn")