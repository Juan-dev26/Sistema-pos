import streamlit as st

st.title("🛒 Sistema POS - Mi Tienda")

if "productos" not in st.session_state:
    st.session_state.productos = []
    st.session_state.precios = []

nombre = st.text_input("Nombre del producto:")
precio = st.number_input("Precio ($):", min_value=0, step=500)

col1, col2 = st.columns(2)
with col1:
    if st.button("➕ Agregar producto"):
        if nombre.strip() != "":
            st.session_state.productos.append(nombre.strip())
            st.session_state.precios.append(precio)
with col2:
    if st.button("🗑️ Nueva venta"):
        st.session_state.productos = []
        st.session_state.precios = []
        st.rerun()

st.subheader("🧾 Recibo de venta")
total = sum(st.session_state.precios)

for i in range(len(st.session_state.productos)):
    st.write(f"**{st.session_state.productos[i]}** -> $ {st.session_state.precios[i]:,}")

st.success(f"TOTAL A COBRAR: $ {total:,}")

pago = st.number_input("¿Con cuánto paga el cliente? ($):", min_value=0, step=1000)
if pago > 0:
    if pago >= total:
        st.info(f"💵 Devuelta (cambio): $ {pago - total:,}")
    else:
        st.error(f"⚠️ Faltan: $ {total - pago:,}")
