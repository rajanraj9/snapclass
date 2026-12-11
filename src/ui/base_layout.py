import streamlit as st

def style_backgroun_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }
                
                .stApp div[data-testid="stColumn"]{
                    background: #E0E3FF !important;
                    padding: 2.5rem !important;
                    border-radius: 5rem !important;
                }
        
  
        </style>  

                """
            ,unsafe_allow_html=True)


def style_backgroun_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        

        </style>  

                """
            ,unsafe_allow_html=True)




    
def style_base_layout():

    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');




         /* Hide Top Bar of streamlit */
            
            #MainMenu, footer, header {
                visibility: hidden;
            }
             
            .block-container {
                padding-top: 1.5rem !important;
            }

            hr {
                border: 0 !important;
                border-top: 1px solid #c8cbe5 !important;
                opacity: 1 !important;
            }

            .stMarkdown h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom:0rem !important;
            }

            [data-testid="stHeading"] h1,
            [data-testid="stHeading"] h2,
            [data-testid="stHeading"] h3 {
                color: #000000 !important;
            }

            [data-testid="stAudioInput"] label,
            [data-testid="stAudioInput"] [data-testid="stWidgetLabel"],
            div[data-testid="stElementContainer"]:has([data-testid="stAudioInput"]) [data-testid="stWidgetLabel"] {
                color: #000000 !important;
            }

            [data-testid="stAudioInput"] > div {
                background-color: #ffffff !important;
                border: 1px solid #d1d5db !important;
                border-radius: 8px !important;
                box-sizing: border-box !important;
            }

            [data-testid="stAudioInputWaveSurfer"],
            [data-testid="stAudioInputWaveformTimeCode"] {
                background-color: #ffffff !important;
            }

            [data-testid="stAudioInputWaveformTimeCode"] {
                color: #000000 !important;
            }

            [data-testid="stLayoutWrapper"]:has([data-testid="stAudioInput"]) > [data-testid="stVerticalBlock"] {
                border: 1px solid #c8cbe5 !important;
                border-radius: 8px !important;
                padding: 16px !important;
                box-sizing: border-box !important;
            }

             h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            } 


            h3, h4, p {
                font-family: 'Outfit', sans-serif;
            }

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform: scale(1.05)
            }

            [data-testid="stTextInput"] [data-baseweb="input"],
            [data-testid="stTextInput"] [data-baseweb="input"] > div,
            [data-testid="stTextInput"] [data-baseweb="input"] > div > div,
            [data-testid="stTextInput"] input,
            [data-testid="stTextInput"] [data-baseweb="input"],
            [data-testid="stTextInput"] div[data-testid="stBaseInputContainer"],
            [data-testid="stTextArea"] [data-baseweb="textarea"],
            [data-testid="stTextArea"] [data-baseweb="textarea"] > div,
            [data-testid="stTextArea"] [data-baseweb="textarea"] > div > div,
            textarea,
            [data-baseweb="textarea"],
            [data-baseweb="textarea"] > div,
            [data-baseweb="textarea"] > div > div,
            [data-testid="stTextArea"] textarea {
                background: #ffffff !important;
                background-color: #ffffff !important;
                background-image: none !important;
                border: none !important;
                box-shadow: none !important;
                outline: none !important;
            }

            [data-testid="stTextInputRootElement"] {
                background-color: #ffffff !important;
                border: 1px solid #ffffff !important;
            }

            [data-testid="stTextInputRootElement"]:focus-within {
                border: 1px solid #ff4b4b !important;
            }

            [data-testid="stTextInputRootElement"] input {
                background-color: #ffffff !important;
                color: #111827 !important;
            }

            [data-testid="stTextInputRootElement"] input::placeholder {
                color: #6b7280 !important;
                opacity: 1 !important;
            }

            [data-testid="stTextInput"] [data-baseweb="input"],
            [data-testid="stTextInput"] div[data-testid="stBaseInputContainer"],
            [data-testid="stTextInput"] div[data-testid="stBaseInputContainer"]:focus-within {
                border: 1px solid #ffffff !important;
                box-shadow: none !important;
            }

            [data-testid="stTextInput"] [data-testid="stWidgetLabel"],
            [data-testid="stTextInput"] [data-testid="stWidgetLabel"] p,
            [data-testid="stTextArea"] [data-testid="stWidgetLabel"],
            [data-testid="stTextArea"] [data-testid="stWidgetLabel"] p,
            [data-testid="stSelectbox"] [data-testid="stWidgetLabel"],
            [data-testid="stSelectbox"] [data-testid="stWidgetLabel"] p {
                color: #000000 !important;
            }

            [data-testid="InputInstructions"],
            [data-testid="InputInstructions"] * {
                color: #000000 !important;
            }

            [data-testid="stCameraInput"] [data-testid="stWidgetLabel"],
            [data-testid="stCameraInput"] [data-testid="stWidgetLabel"] p {
                color: #000000 !important;
            }

        </style>  

                """
            ,unsafe_allow_html=True)

  