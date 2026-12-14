import streamlit as st

st.title("🛒 Sistema POS - Mi Tienda")

if "carrito" not in st.session_state:
    st.session_state.carrito = []
if "ventas_dia" not in st.session_state:
    st.session_state.ventas_dia = []

nombre = st.text_input("Nombre del producto:")
col_cant, col_prec = st.columns(2)
with col_cant:
    cantidad = st.number_input("Cantidad:", min_value=1, value=1, step=1)
with col_prec:
    precio = st.number_input("Precio unitario ($):", min_value=0, step=500)

if st.button("➕ Agregar producto"):
    if nombre.strip() != "" and precio > 0:
        subtotal = cantidad * precio
        st.session_state.carrito.append({
            "nombre": nombre.strip(),
            "cantidad": cantidad,
            "precio": precio,
            "subtotal": subtotal
        })

st.subheader("🧾 Recibo de venta")
total = sum(prod["subtotal"] for prod in st.session_state.carrito)

for prod in st.session_state.carrito:
    st.write(f"**{prod['cantidad']}x {prod['nombre']}** ($ {prod['precio']:,} c/u) -> **$ {prod['subtotal']:,}**")

st.success(f"TOTAL A COBRAR: $ {total:,}")

pago = st.number_input("¿Con cuánto paga el cliente? ($):", min_value=0, step=1000)
if pago > 0:
    if pago >= total:
        st.info(f"💵 Devuelta (cambio): $ {pago - total:,}")
    else:
        st.error(f"⚠️ Faltan: $ {total - pago:,}")

col1, col2 = st.columns(2)
with col1:
    if st.button("✅ Finalizar venta"):
        if total > 0:
            st.session_state.ventas_dia.append(total)
            st.session_state.carrito = []
            st.rerun()
with col2:
    if st.button("🗑️ Cancelar recibo"):
        st.session_state.carrito = []
        st.rerun()

with st.sidebar:
    st.header("📊 Cierre de Caja")
    total_caja = sum(st.session_state.ventas_dia)
    st.metric("Ventas realizadas", len(st.session_state.ventas_dia))
    st.metric("Total en caja hoy", f"$ {total_caja:,}")
    
    if len(st.session_state.ventas_dia) > 0:
        reporte = "Venta,Total\n" + "\n".join(f"{i+1},{v}" for i, v in enumerate(st.session_state.ventas_dia))
        st.download_button("📥 Descargar cierre (CSV)", reporte, "cierre_caja.csv", "text/csv")
        
    if st.button("🔄 Reiniciar turno"):
        st.session_state.ventas_dia = []
        st.rerun()
