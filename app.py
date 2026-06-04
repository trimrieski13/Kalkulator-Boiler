import streamlit as st

st.title("Kalkulator Efisiensi Boiler (%)")
st.header("Input Data Boiler")

total_steam = st.number_input ("Total Steam (t/h)", value=1066.68)
entalpi_steam = st.number_input("Entalpi Steam (kcal/kg)", value=810.0)
entalpi_air = st.number_input("Entalpi Feedwater (kcal/kg)", value=85.67)
coal1 =  st.number_input("Flow Batubara 1 (t/h)", value=83.64)
coal2 =  st.number_input("Flow Batubara 2 (t/h)", value=81.98)
kalor_batubara = st.number_input("Nilai Kalor Batubara (Kcal/kg)", value=5325.0)
kalor_cofiring = st.number_input("Nilai Kalor Cofiring (Kcal/kg)", value=0.0)

if kalor_cofiring > 0: nilai_kalor = kalor_cofiring
else:
    nilai_kalor = kalor_batubara
if st.button("Hitung Efisiensi Boiler"):
    coal_total = (coal1+coal2)*1000
    Efisiensi_Boiler = (total_steam*1000*(entalpi_steam-entalpi_air))/(coal_total*nilai_kalor)*100
    st.success(f"Efisiensi Boiler={Efisiensi_Boiler:.2f}%")