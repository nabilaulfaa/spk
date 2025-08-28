import streamlit as st

# Judul Aplikasi
st.markdown("### Selamat datang di aplikasi serbaguna!")


# Tabs untuk navigasi fitur
tab1, tab2, tab3 = st.tabs(["Kalkulator", "Konversi Suhu", "Fibonacci"])

# 1. Kalkulator
with tab1:
    st.subheader(" Kalkulator Sederhana")
    col1, col2 = st.columns(2)

    with col1:
        a = st.number_input("Masukkan Angka Pertama", value=0.0)

    with col2:
        b = st.number_input("Masukkan Angka Kedua", value=0.0)

    operator = st.radio("Pilih Operator", ["+", "-", "*", "/"], horizontal=True)

    if st.button("Hitung", key="calc"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "*":
            hasil = a * b
        elif operator == "/":
            hasil = a / b if b != 0 else "Error: Pembagian dengan 0"
        st.success(f"Hasil: {hasil}")


# 2. Konversi Suhu
with tab2:
    st.subheader("Konversi Suhu")

    col1, col2 = st.columns(2)
    with col1:
        nilai = st.number_input("Masukkan Nilai Suhu", value=0.0)

    with col2:
        asal = st.selectbox("Dari", ["Celcius", "Reamur", "Fahrenheit"])

    tujuan = st.radio("Konversi ke:", ["Celcius", "Reamur", "Fahrenheit"], horizontal=True)

    def convert_temp(value, from_unit, to_unit):
        # ubah ke Celcius dulu
        if from_unit == "Celcius":
            c = value
        elif from_unit == "Reamur":
            c = value * 5/4
        elif from_unit == "Fahrenheit":
            c = (value - 32) * 5/9

        # konversi ke tujuan
        if to_unit == "Celcius":
            return c
        elif to_unit == "Reamur":
            return c * 4/5
        elif to_unit == "Fahrenheit":
            return (c * 9/5) + 32

    if st.button("Konversi", key="temp"):
        hasil = convert_temp(nilai, asal, tujuan)
        st.success(f"Hasil Konversi: {hasil:.2f} {tujuan}")


# 3. Deret Fibonacci
with tab3:
    st.subheader("Deret Fibonacci")

    n = st.number_input("Masukkan jumlah n", min_value=1, value=5, step=1)

    def fibonacci(n):
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        return fib[:n]

    if st.button("Generate", key="fibo"):
        deret = fibonacci(n)
        st.success(f"Deret Fibonacci hingga {n} angka: {deret}")
        st.line_chart(deret)  
