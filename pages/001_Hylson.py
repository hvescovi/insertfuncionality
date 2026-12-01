import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(
    page_title="Pulse | Painel de Projetos",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Estilo ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0b1020; color: #eef2ff; }
[data-testid="stSidebar"] { background: #111a2e; border-right: 1px solid #26324b; }
[data-testid="stSidebar"] * { color: #e5eaf7; }
.hero {
  padding: 26px 30px; border-radius: 22px;
  background: linear-gradient(120deg, #172554 0%, #312e81 52%, #164e63 100%);
  border: 1px solid #3b4a78; margin-bottom: 22px;
}
.hero h1 { font-family: Manrope; font-size: 2.2rem; margin: 0; color: white; }
.hero p { color: #c7d2fe; margin: 7px 0 0; font-size: 1rem; }
.kpi {
  background: #151f35; border: 1px solid #293752; border-radius: 17px;
  padding: 18px 20px; min-height: 118px;
}
.kpi-label { color: #9eacc7; font-size: .86rem; }
.kpi-value { color: #f8fafc; font-family: Manrope; font-size: 2rem; font-weight: 800; margin-top: 4px; }
.kpi-note { color: #5eead4; font-size: .8rem; margin-top: 2px; }
.section-title { font-family: Manrope; font-weight: 700; font-size: 1.15rem; margin: 8px 0 12px; }
.panel {
  background: #151f35; border: 1px solid #293752; border-radius: 17px;
  padding: 18px 20px;
}
div[data-testid="stDataFrame"] { border: 1px solid #293752; border-radius: 12px; }
.stButton button, .stFormSubmitButton button {
  border-radius: 10px; font-weight: 700; border: 0;
}
small, .muted { color: #9eacc7; }
</style>
""", unsafe_allow_html=True)

# ---------- Dados de demonstração ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = pd.DataFrame([
        ["Portal acadêmico", "Implementar tela de login", "Em andamento", "Alta", "Ana", date(2026, 12, 5)],
        ["Portal acadêmico", "Revisar layout responsivo", "Concluída", "Média", "Bruno", date(2026, 11, 28)],
        ["App de reservas", "Modelar banco de dados", "Em andamento", "Alta", "Carla", date(2026, 12, 8)],
        ["App de reservas", "Criar protótipo navegável", "A fazer", "Média", "Diego", date(2026, 12, 12)],
        ["Site institucional", "Levantar requisitos", "Concluída", "Baixa", "Ana", date(2026, 11, 25)],
        ["Site institucional", "Publicar primeira versão", "A fazer", "Alta", "Bruno", date(2026, 12, 15)],
        ["Portal acadêmico", "Testes de integração", "A fazer", "Média", "Carla", date(2026, 12, 18)],
    ], columns=["Projeto", "Tarefa", "Status", "Prioridade", "Responsável", "Prazo"])

# ---------- Barra lateral ----------
with st.sidebar:
    st.markdown("## ⚡ PULSE")
    st.caption("WORKSPACE • PROJETOS")
    page = st.radio("NAVEGAÇÃO", ["Visão geral", "Tarefas", "Cadastrar tarefa"], label_visibility="collapsed")
    st.divider()
    st.markdown("### 🎛️ Filtros")
    projects = ["Todos"] + sorted(st.session_state.tasks["Projeto"].unique().tolist())
    selected_project = st.selectbox("Projeto", projects)
    st.markdown("---")
    st.caption("Demonstração interativa • Dados locais")

df = st.session_state.tasks.copy()
if selected_project != "Todos":
    df = df[df["Projeto"] == selected_project]

# ---------- Cabeçalho ----------
st.markdown("""
<div class="hero">
  <h1>Olá! Este é o seu espaço de trabalho. ✨</h1>
  <p>Acompanhe projetos, organize entregas e transforme ideias em resultados.</p>
</div>
""", unsafe_allow_html=True)

if page == "Visão geral":
    total = len(df)
    done = int((df["Status"] == "Concluída").sum())
    doing = int((df["Status"] == "Em andamento").sum())
    todo = int((df["Status"] == "A fazer").sum())
    progress = round(done / total * 100) if total else 0

    c1, c2, c3, c4 = st.columns(4)
    metrics = [
        (c1, "📌", "Tarefas no painel", total, "No filtro atual"),
        (c2, "🚀", "Em andamento", doing, "Trabalho em execução"),
        (c3, "✅", "Concluídas", done, f"{progress}% do total"),
        (c4, "🗂️", "A fazer", todo, "Na fila de trabalho"),
    ]
    for col, emoji, label, value, note in metrics:
        with col:
            st.markdown(f'<div class="kpi"><div class="kpi-label">{emoji} {label}</div><div class="kpi-value">{value}</div><div class="kpi-note">{note}</div></div>', unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.15, 1])
    with left:
        st.markdown('<div class="section-title">📊 Tarefas por status</div>', unsafe_allow_html=True)
        status_data = df["Status"].value_counts().rename_axis("Status").reset_index(name="Quantidade")
        if not status_data.empty:
            fig = px.bar(status_data, x="Status", y="Quantidade", color="Status",
                         color_discrete_map={"Concluída": "#2dd4bf", "Em andamento": "#818cf8", "A fazer": "#fbbf24"},
                         template="plotly_dark")
            fig.update_layout(height=310, margin=dict(l=10,r=10,t=20,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Nenhuma tarefa para exibir.")
    with right:
        st.markdown('<div class="section-title">🎯 Distribuição por prioridade</div>', unsafe_allow_html=True)
        priority_data = df["Prioridade"].value_counts().rename_axis("Prioridade").reset_index(name="Quantidade")
        if not priority_data.empty:
            fig = px.pie(priority_data, names="Prioridade", values="Quantidade", hole=.62,
                         color="Prioridade", color_discrete_map={"Alta":"#fb7185","Média":"#818cf8","Baixa":"#2dd4bf"},
                         template="plotly_dark")
            fig.update_layout(height=310, margin=dict(l=10,r=10,t=20,b=10), paper_bgcolor="rgba(0,0,0,0)", legend_title="")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Nenhuma tarefa para exibir.")

    st.markdown('<div class="section-title">🕒 Próximas entregas</div>', unsafe_allow_html=True)
    upcoming = df[df["Status"] != "Concluída"].sort_values("Prazo").head(5).copy()
    if not upcoming.empty:
        upcoming["Prazo"] = pd.to_datetime(upcoming["Prazo"]).dt.strftime("%d/%m/%Y")
        st.dataframe(upcoming, use_container_width=True, hide_index=True)
    else:
        st.success("Tudo em dia! Não há entregas pendentes.")

elif page == "Tarefas":
    st.markdown('<div class="section-title">🧩 Todas as tarefas</div>', unsafe_allow_html=True)
    status_filter = st.multiselect("Filtrar por status", ["A fazer", "Em andamento", "Concluída"], default=["A fazer", "Em andamento", "Concluída"])
    view = df[df["Status"].isin(status_filter)].copy()
    view["Prazo"] = pd.to_datetime(view["Prazo"]).dt.strftime("%d/%m/%Y")
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.caption(f"Exibindo {len(view)} tarefa(s).")

else:
    st.markdown('<div class="section-title">➕ Adicionar uma tarefa</div>', unsafe_allow_html=True)
    with st.form("new_task", clear_on_submit=True):
        a, b = st.columns(2)
        project = a.text_input("Nome do projeto", placeholder="Ex.: Sistema de biblioteca")
        title = b.text_input("Descrição da tarefa", placeholder="Ex.: Criar modelo entidade-relacionamento")
        c, d, e = st.columns(3)
        owner = c.text_input("Responsável", placeholder="Nome")
        status = d.selectbox("Status", ["A fazer", "Em andamento", "Concluída"])
        priority = e.selectbox("Prioridade", ["Baixa", "Média", "Alta"])
        deadline = st.date_input("Prazo", value=date.today())
        submitted = st.form_submit_button("✨ Cadastrar tarefa", use_container_width=True)
        if submitted:
            if project.strip() and title.strip():
                new_row = pd.DataFrame([[project.strip(), title.strip(), status, priority, owner.strip() or "Não definido", deadline]],
                                       columns=st.session_state.tasks.columns)
                st.session_state.tasks = pd.concat([st.session_state.tasks, new_row], ignore_index=True)
                st.success("Tarefa cadastrada com sucesso!")
                st.rerun()
            else:
                st.error("Preencha o nome do projeto e a descrição da tarefa.")

st.markdown("---")
st.caption("⚡ PULSE • Um exemplo de dashboard feito com Streamlit e Plotly")