import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello, Streamlit!")
st.markdown("Have a great day!")
st.write("*This is* **CST 1510** class")
st.markdown("*`This` is* **CST 1510** class")

data=pd.DataFrame(np.random.randn(20,3), columns = ["A", "B", "C"])
st.write(data)
st.line_chart(data)
st.write("HI")