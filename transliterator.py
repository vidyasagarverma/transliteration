import joblib

import tensorflow as tf
import streamlit as st
UNIT=256
from transliteration import Translator

en = joblib.load('metadata/english')
hi = joblib.load('metadata/hindi')

model = Translator(UNIT, en, hi)

model.load_weights('metadata/weights_2')
st.title(" Devanagari ")

input = st.text_input("Input")

st.write("Output")
output=model.translate([input])[0]
st.text_area(label =" ",value=output)
