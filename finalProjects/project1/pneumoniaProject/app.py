!pip install streamlit
import streamlit as st
@st.Cache(allow_output_mutation=True)
def get_model():
    return load_model('/content/pneumonia_model.h5')
model=get_model()
IMG_SIZE=64
st.header("X-ray Detection of Pneumonia")
uploaded_file=st.file_uploader("Upload an X-ray image",type=["jpg","jpeg","png"])
if uploaded_file():
  img=Image.open(uploaded_file).convert('RGB').resize((IMG_SIZE,IMG_SIZE))
  img=np.array(img)/255.0xs
  img=np.expand_dims(img_array,axis=0)
  prediction=model.predict(img)[0][0]
  if prediction>0.5:
    label="pneumonia"
    confidence=prediction
  else:
    label="Normal"
    confidence=1-prediction
st.markdown(f"prediction:{label}")
st.markdown(f"confidence:{confidence*100:.2f}%")