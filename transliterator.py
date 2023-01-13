import joblib

import tensorflow as tf
import streamlit as st

from transliteration import Translator, UNIT

en = joblib.load('metadata/english')
hi = joblib.load('metadata/hindi')

model = Translator(UNIT, en, hi)

model.load_weights('metadata/weights_2')
st.title(" Devanagari ")

input = st.text_input("Input", value = "Dukh")

st.write("Output")
output=model.translate([input])
st.text_area(label =" ",value=output)
