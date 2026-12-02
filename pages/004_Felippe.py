import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Pulse Lite", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stApp { background: #0b1020; color: #eef2ff; }
[data-testid="stSidebar"] { background: #111a2e; }
.hero {
  padding: 20px 24px; border-radius: 18px;
  background: linear-gradient(120deg, #172554, #312e81, #164e63);
  margin-bottom: 18px;
}
.hero h1 { margin: 0; font-size: 1.8rem; color: #fff; }
.hero p { margin: 6px 0 0; color: #c7d2fe; }
.kpi {
  background: #151f35; border: 1px solid #293752;
  border-radius: 14px; padding: 14px 18px;
}
.kpi-label { color: #9eacc7; font-size: 0.85rem; }
.kpi-value { color: #f8fafc; font-size: 1.7rem; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

if "tasks" not in st.session_state:
    st.session_state.tasks = pd.DataFrame([
        ["Portal", "Tela de login", "Em andamento", "Alta", date(2026, 12, 5)],
        ["Portal", "Layout responsivo", "Concluída", "Média", date(2026, 11, 28)],
        ["App", "Banco de dados", "Em andamento", "Alta", date(2026, 12, 8)],
        ["App", "Protótipo", "A fazer", "Baixa", date(2026, 12, 12)],
    ], columns=["Projeto", "Tarefa", "Status", "Prioridade", "Prazo"])

with st.sidebar:
    st.header("⚡ Pulse Lite")
    projects = ["Todos"] + sorted(st.session_state.tasks["Projeto"].unique().tolist())
    selected_project = st.selectbox("Filtrar projeto", projects)

df = st.session_state.tasks.copy()
if selected_project != "Todos":
    df = df[df["Projeto"] == selected_project]

st.markdown("""
<div class="hero">
  <h1>Painel Simples de Tarefas</h1>
  <p>Acompanhe o andamento e cadastre novas entregas em um só lugar.</p>
</div>
""", unsafe_allow_html=True)

total = len(df)
done = int((df["Status"] == "Concluída").sum())
doing = int((df["Status"] == "Em andamento").sum())
todo = int((df["Status"] == "A fazer").sum())

c1, c2, c3, c4 = st.columns(4)
for col, label, val in [
    (c1, "Total", total),
    (c2, "A fazer", todo),
    (c3, "Em andamento", doing),
    (c4, "Concluídas", done),
]:
    col.markdown(
        f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{val}</div></div>',
        unsafe_allow_html=True,
    )

st.write("")
col_chart, col_form = st.columns([1.2, 1])

with col_chart:
    st.subheader("Tarefas por status")
    if not df.empty:
        chart_df = df["Status"].value_counts().reset_index(name="Quantidade")
        fig = px.bar(chart_df, x="Status", y="Quantidade", color="Status", template="plotly_dark")
        fig.update_layout(height=280, showlegend=False, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem tarefas para este filtro.")

with col_form:
    st.subheader("Nova tarefa")
    with st.form("add_task", clear_on_submit=True):
        proj = st.text_input("Projeto", placeholder="Ex.: Site")
        task = st.text_input("Tarefa", placeholder="Ex.: Criar página inicial")
        status = st.selectbox("Status", ["A fazer", "Em andamento", "Concluída"])
        prio = st.selectbox("Prioridade", ["Baixa", "Média", "Alta"])
        prazo = st.date_input("Prazo", value=date.today())
        if st.form_submit_button("Adicionar", use_container_width=True):
            if proj.strip() and task.strip():
                new_row = pd.DataFrame([[proj.strip(), task.strip(), status, prio, prazo]], columns=st.session_state.tasks.columns)
                st.session_state.tasks = pd.concat([st.session_state.tasks, new_row], ignore_index=True)
                st.rerun()
            else:
                st.warning("Preencha Projeto e Tarefa.")

st.subheader("Lista de tarefas")
view = df.copy()
if not view.empty:
    view["Prazo"] = pd.to_datetime(view["Prazo"]).dt.strftime("%d/%m/%Y")
st.dataframe(view, use_container_width=True, hide_index=True)