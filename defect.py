import os
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

import google.generativeai as genai

from PIL import Image # pillow is used to load, save and manipulate images

st.set_page_config(page_title="Defect Detection", page_icon="👨🏾‍💻", layout="wide")

st.title('AI Asssitant for :green[Structural Defect and Analysis]')
st.subheader(':blue[Prototype for automated structural defect analysis]',divider=True)

with st.expander("About the application:"):
    st.markdown(f"""This prototype is used to detect the structural defects and 
                analyze the defects using AI-Powered system.
                - **Defect Detection**: Automatically detects the structural defects in the given images like cracks, misalignments and other anomalies.
                - **Recommendations**: Provides solutions and recommendations based on the defects. 
                - **Report Generation**: Creates a detailed report for the documentation and future purposes.""")

key = os.getenv('GOOGLE_API_KEY')
genai.configure(api_key=key)

st.subheader("Upload the Image here")
input_image = st.file_uploader("Upload the Image here", type=["jpg", "jpeg", "png"])

if input_image:
    img = Image.open(input_image)
    st.image(img, caption = 'Uploaded Image')
    
prompt = f'''Act as a structural and civil engineer and provide the necessary details in proper bullet points
in more precise way (maximum 3 lines) and answer the following questions:

1. Is there any structural defects such as cracks, bends, damage in the given image and give the probability of the defect?
2. What is the severity level of the defect like minor, moderate or major?
3. What is the possible cause for the given defect, considering the material damage, environmental damage, human error or any other reason?
4. Under what conditions the defect shown will propage further in future?
5. Say whether we can repair this defect or not? If not say whether we can replace this structure or not?
6. Suggest the remedies to repair the defect caused including the materials used to repair the defect.
7. Say whether the defect shown with affect the surrounding and give probability for that.
8. Say whether we need to monitor the defected area after repair or replacements.
9. Dose the observed defect has any dependency on industries.
10. What are the possibilities for the defect to happen again.
11.what are the possibilities for the defects to happen again?
12. Identify the resolution of the image. 
13.Identfiy the objects and colours in the image. 
14.Explain the image. 
15.Identify the area and landscapes in the image. 
16.Based on the image given identify the year in which this image was captured?
 
'''

model = genai.GenerativeModel('gemini-2.0-flash')

def generate_result(prompt,img):
    
    result = model.generate_content(f'''Using the given prompt {prompt} analyze the given image{img} and
                                    generate the results based on the prompt''')
    return result.text

submit = st.button("Analyze the defect")

if submit:
    with st.spinner("Analyzing..."):
        response = generate_result(prompt, img)
        
        st.markdown(":green[Results]")
        st.write(response)         
