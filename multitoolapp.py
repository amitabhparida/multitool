import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import re
import io
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Parts.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(model="gemin-2.0-flash", contents=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error:{str(e)}"
    


def run_ai_teaching_assistant():
    st.title("AI Teaching Assistant")
    st.write("Ask me anything about various subject")

    if "history_data" not in st.session_state:
        st.session_state.history_data=[]

    col_clear,col_export=st.columns([1,2])

    with col_clear:
        if st.button("clear conversation", kry="clear_data"):
            st.session_state.history_data=[]

    with col_export:
        if st.session_state.history_data:
            export_text="" 
            for idx,qa in enumerate(st.session_state.history_data,start=1):
                export_text+=f"Q{idx} : {qa['question']}\n"
                export_text+=f"A{idx} : {qa['answer']}\n\n"

            bio=io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)

            st.download_button(label="Export chat history", data=bio,file_name="AI_teaching_assistant.txt")
        
        user_input=st.text_input("Enter your question, i will help you with an answer", key="input_data")
        if st.button("Ask", key="ask_data"):
            if user_input.strip():
                with st.spinner("Generating AI response........"):
                    response=generate_response(user_input.strip(), temperature=0.3)
                
                st.session_state.history_data.append({"question":user_input.strip(),"answer":response})
                st.experimental_rerun()
            else:
                st.warning("please enter a question before clicking ask button")
        
        st.markdown("conversation History")
        for idx,qa in enumerate(st.session_state.history_data,start=1):
            st.markdown(f"Q{idx}:{qa['question']}")
            st.markdown(f"A{idx}:{qa['answer']}")
def generate_math_response(prompt,temperature=0.1):
    system_prompt="your math mastermind, an exper mathematics problem solver"
    try:
        full_prompt=f"{system_prompt} MAth problem solver: {prompt}"
        contents=[types.Content(role="user",parts=types.part.from_text(text=full_prompt))]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.gnerate.content(model="gemini-2.0-flash",contents=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error : {str(e)}"
    
def run_math_mastermind():
    st.title("Math Mastermind")
    st.write("your Experth Mathematical solver")
    if "history_mm" not in st.session_state:
        st.session_state.history_mm=[]
    if "input_key_mm" not in st.session_state:
        st.session_state.input_key_mm=0

    col_clear,col_export=st.columns([1,2])

    with col_clear:
        if st.button("clear conersation", key="clear_mm"):
            st.session_state.history_mm=[]
            st.experimental_rerun()

    with col_export:
        if st.session.history_mm:
            export_text=""
            for idx,qa in enumerate(st.session_state.history_mm, start=1):
                export_text+=f"Q{idx}: {qa['question']}\n"
                export_text+=f"A{idx}: {qa['answer']}\n\n"

            bio=io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)

            st.download_button(label="Export Math solutions", data=bio,file_name="math.tetx",mine="text/plain")
        
        with st.form(key="math_form", clear_on_submit=True):
            user_input=st.text_area("enter your msth problem here", height=100,placeholder="ex:solve x**2+5x+6=0",key=f"user_input_{st.session_state.input_key_mm}")
        
        col1,col2=st.columns([3,1])
        with col1:
            submitted=st.form_submit_button("solve problem",user_container_width=True)
        with col2:
            difficulty=st.selectbox("Level",["Basic","Intermediate","Advanced"],index=1)

        if submitted and user_input.strip():
            enhanced_prompt=f"[{difficulty} level]{user_input.strip()}"

            with st.spinner("Analyzing and solving your problem"):
                response=generate_math_response(enhanced_prompt)

            st.session_state.history_mm.insert(0,{"question":user_input.strip(),"answer":response,"difficulty":difficulty})
            st.session_state.input_key_mm+=1
            st.experimental_rerun()

        elif submitted and not user_input.strip():
            st.warning("please ener a math problem before clicking on a solve problem")

    if st.session_state.history_mm:
        st.markdown("solution history")
        for idx,qa in enumerate (st.session_state.history_mm):
            question_num=len(st.session_state.history_mm)-idx
            difficulty_badge=f"[{qa.get("difficulty","N/A")}]"
            st.markdown(f"problem {question_num}{difficulty_badge} : {qa['question']}")
            st.markdown(f"solution {question_num}: {qa['answer']}")

def main():
    st.sidebar.title("choose AI feature")
    options=st.sidebar.selectbox("",["AI Teaching Assistant","Math Mastermind"])
    if options=="AI Teaching Asssistant":
        run_ai_teaching_assistant()
    elif options=="Math Mastermind":
        run_math_mastermind()

if __name__=="__main__":
    main()

    




