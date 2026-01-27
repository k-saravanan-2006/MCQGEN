import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file,get_table_data
import streamlit as st
from langchain.callbacks import get_openai_callback
from src.mcqgenerator.MCQGenerator import generate_evaluate_chain
from src.mcqgenerator.logger import logging 

#loading json file
with open("C:\Users\Swetha K\Desktop\SAIRAM CLG\PROGRAMS\3.PYTHON\GEN AI\MCQGEN\Response.json", 'r') as file:
    RESPONSE_JSON = json.load(file)  

#creating a title for the app
st.title("MCQ Creator Application with LangChain )()(")

#create a form using st.form
with st.form("user_inputs"):
    #File Upload
    uploaded_file = st.file_uploader("upload a PDF or txt file")

    #Input Fields
    mcq_count = st.number_input("No. of MCQs",min_value=3,max_value=50)

    #Subject
    subject = st.text_input("complexity level of Questions", max_chars=20,placeholder="Simple")

    #Add Button
    button = st.form_submit_button("Create MCQs")