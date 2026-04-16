import streamlit as st
from PIL import Image
from api_calling import generating_Hints,generating_Solutions

st.title("AI Code Debugger App",anchor=False)
st.markdown("AI-powered tool that automatically detects, explains, and fixes errors in your code.")
st.divider()

with st.sidebar:
    st.header("Controls")
    
    try:
        files = st.file_uploader("Upload image of your Code",
                                type=['PNG','JPG','JPEG'],
                                accept_multiple_files=True
                                )
    except Exception:
        st.error("⚠️ Unable to load file uploader. Please refresh the page and try again.")
        st.stop()
        
    if files:
        if len(files) > 3:
            st.error("⚠️ You can upload a maximum of 3 images only. Please remove extra files and try again.")
            st.stop()
            
        st.subheader("Images Uploaded")
        
        col = st.columns(len(files))
        for i,image in enumerate(files):
            with col[i]:
                st.image(image)
    
    options = st.selectbox("Select your Option",
                        ('Hints','Solution with code'),
                        index=None
                        )
    button = st.button("Debug Code",type="primary")
    
if button:
    if not files:
        st.error("Please upload an image")
        st.stop()
    if not options:
        st.error("Select an option")
        st.stop()
    
    
    images = []
    for image in files:
        pil_image = Image.open(image).convert("RGB")
        images.append(pil_image)
        
    if files and options:    
        with st.container(border=True):
            if options == "Hints":
                st.subheader("Your Code Hints")
                try:
                    with st.spinner("AI is generating your code Hints..."):
                        hints = generating_Hints(images)
                        st.markdown(hints)
                except Exception:
                    st.error("❌ Failed to generate hints. The AI service might be busy or unreachable. Please try again in a moment.")
                
                
            if options == "Solution with code":
                st.subheader("Your Code Solutions")
                try:
                    with st.spinner("AI is generating your code Solutions..."):
                        solutions = generating_Solutions(images)
                        st.markdown(solutions)
                except Exception:
                    st.error("❌ Failed to generate solution. Please check your internet connection or API key and try again.")
        