import streamlit as st

st.header('st.multiselect')

options = st.multiselect(
    'What are you favorite colors',
    ['Green', 'Red', 'Yellow', 'Blue'],
    ['Yellow', 'Blue'])

st.write('you selected:',options)