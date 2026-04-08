import streamlit as st

#title name
st.title("Road map")



#display table
if roadmap_data:
    st.subheader("Your Roadmap")
    st.markdown(s"**Goal**: {goal} \n **speed**:{speed}\n**duration**:{data_range}")
    df.pd.DataFrame(roadmap_data,columns={'Day',"topic",'leetcode','youtube'})