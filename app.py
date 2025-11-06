import streamlit as st

# Dados do encontro (personalize)
LOCAL = "Potiguar"
DATA = "09/11/2025"
HORA = "20:30"

# Layout Streamlit
st.set_page_config(page_title="Quer sair comigo?", layout="wide")
if 'page' not in st.session_state:
    st.session_state.page = 'main'

# HTML/JS do botão "Não" fugitivo
NAO_HTML = """
<div id="btn-area" style="width:100vw;height:100vh;display:flex;justify-content:center;align-items:center;position:fixed;left:0;top:0;pointer-events:none;z-index:5;">
    <button id="nao-btn" style="font-size:32px; padding:25px 68px; border-radius:16px; background:#202020; color:white; border:none; font-weight:500; cursor:pointer; position:relative;pointer-events:auto;">
        Não
    </button>
</div>
<script>
const naoBtn = document.getElementById('nao-btn');
const margin = 16;
let ativado = false;
naoBtn.style.position = 'relative';

document.body.style.overflow = 'hidden';
document.body.style.height = '100vh';
document.documentElement.style.overflow = 'hidden';
document.documentElement.style.height = '100vh';

document.body.addEventListener('mousemove', function(e){
    const rect = naoBtn.getBoundingClientRect();
    const distX = e.clientX - (rect.left + rect.width/2);
    const distY = e.clientY - (rect.top + rect.height/2);
    const dist = Math.sqrt(distX*distX + distY*distY);

    if(dist < 80 && !ativado){
        ativado = true;
        const absLeft = rect.left;
        const absTop = rect.top;
        naoBtn.style.position = 'fixed';
        naoBtn.style.left = absLeft + 'px';
        naoBtn.style.top = absTop + 'px';
        naoBtn.style.zIndex = 9999;
        return;
    }
    if(ativado && dist < 90){
        const maxX = window.innerWidth - naoBtn.offsetWidth - margin;
        const maxY = window.innerHeight - naoBtn.offsetHeight - margin;
        naoBtn.style.left = (Math.random() * maxX) + 'px';
        naoBtn.style.top = (Math.random() * maxY) + 'px';
    }
});
</script>
"""

st.markdown("""
<style>
.stApp { background: #ffc0cb !important; overflow:hidden !important; height: 100vh !important; }
html, body { overflow:hidden !important; height:100vh !important; }
#btn-area { height:100vh !important; width:100vw !important; }
h1 { font-size: 2.5em !important; text-align: center; color: white; font-weight: bold; margin-top: 6vw;}
.botao-central {
    display: flex; justify-content: center; align-items: center; gap: 30px; margin-top: 3vw;
}
.stButton > button {
    font-size: 32px !important;
    padding: 25px 68px !important;
    border-radius: 16px !important;
    font-weight: 500 !important;
    border: none !important;
    background-color: #202020 !important;
    color: white !important;
    margin: 0 !important;
    z-index: 10;
}
.card {
    background:#fff;
    border-radius:16px;
    padding:26px 30px;
    box-shadow:0 4px 18px #4445;
    display:inline-block;
    margin-top:15vh;
    text-align:center;
}
.card-title { font-size:1.8em; font-weight:700; color:#222831; margin-bottom:12px; letter-spacing:1px;}
.card-info { font-size:1.1em; margin-bottom:8px; color:#222831; font-weight:500; letter-spacing:1px;}
span.card-label { color:#393939; font-weight:600; }
</style>
""", unsafe_allow_html=True)

if st.session_state.page == 'main':
    st.markdown('<h1>Quer sair comigo?</h1>', unsafe_allow_html=True)
    st.markdown('<div class="botao-central">', unsafe_allow_html=True)
    col_sim, col_nao = st.columns([1,1], gap="small")
    with col_sim:
        if st.button("Sim", key="sim_btn"):
            st.session_state.page = 'sim'
    with col_nao:
        st.components.v1.html(NAO_HTML, height=100)
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.page == 'sim':
    st.markdown(
        f'''
        <div class="card">
          <div class="card-title">Detalhes do encontro</div>
          <div class="card-info"><span class="card-label">Local:</span> {LOCAL}</div>
          <div class="card-info"><span class="card-label">Data:</span> {DATA}</div>
          <div class="card-info"><span class="card-label">Hora:</span> {HORA}</div>
        </div>
        ''', unsafe_allow_html=True
    )
    if st.button("Voltar"):
        st.session_state.page = 'main'
