import streamlit as st

st.set_page_config(
    page_title="Felipe | Explorador de Receitas",
    page_icon="🍲",
    layout="wide",
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff7ed 0%, #fffbeb 55%, #ecfdf5 100%);
}
[data-testid="stSidebar"] {
    background: #2f4f3b;
}
[data-testid="stSidebar"] * {
    color: #f8fafc;
}
.hero {
    background: linear-gradient(120deg, #166534, #65a30d);
    color: white;
    padding: 28px 32px;
    border-radius: 24px;
    margin-bottom: 24px;
}
.hero h1 {
    margin: 0;
    font-size: 2.4rem;
}
.hero p {
    margin: 8px 0 0;
    color: #dcfce7;
}
.recipe-card {
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid #dbe7d3;
    border-radius: 18px;
    padding: 20px;
    min-height: 255px;
    box-shadow: 0 8px 24px rgba(47, 79, 59, 0.08);
}
.recipe-card h3 {
    color: #365b43;
    margin-top: 0;
}
.tag {
    display: inline-block;
    background: #ecfccb;
    color: #3f6212;
    border-radius: 999px;
    padding: 4px 10px;
    font-size: 0.78rem;
    margin-right: 4px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🍲 Mesa Verde</h1>
  <p>Receitas rápidas, saudáveis e cheias de sabor para inspirar o seu dia.</p>
</div>
""", unsafe_allow_html=True)

recipes = [
    {
        "name": "Bowl tropical",
        "category": "Vegetariana",
        "time": 15,
        "level": "Fácil",
        "description": "Quinoa, manga, abacate e folhas frescas com molho cítrico.",
        "emoji": "🥭",
    },
    {
        "name": "Salmão com ervas",
        "category": "Proteína",
        "time": 25,
        "level": "Médio",
        "description": "Salmão assado com limão, ervas e legumes crocantes.",
        "emoji": "🐟",
    },
    {
        "name": "Creme de abóbora",
        "category": "Vegetariana",
        "time": 35,
        "level": "Fácil",
        "description": "Abóbora, gengibre e coco batidos até ficar bem cremoso.",
        "emoji": "🎃",
    },
    {
        "name": "Panquecas de banana",
        "category": "Café da manhã",
        "time": 20,
        "level": "Fácil",
        "description": "Panquecas fofas com banana, aveia e canela.",
        "emoji": "🥞",
    },
    {
        "name": "Frango ao pesto",
        "category": "Proteína",
        "time": 30,
        "level": "Médio",
        "description": "Peito de frango grelhado com pesto de manjericão e arroz.",
        "emoji": "🍗",
    },
    {
        "name": "Granola crocante",
        "category": "Café da manhã",
        "time": 40,
        "level": "Fácil",
        "description": "Aveia, castanhas e frutas secas assadas com mel.",
        "emoji": "🌾",
    },
]

with st.sidebar:
    st.markdown("## 🍃 Mesa Verde")
    st.caption("Seu catálogo pessoal de receitas")
    search = st.text_input("Pesquisar", placeholder="Nome ou ingrediente")
    category = st.selectbox(
        "Categoria",
        ["Todas", "Vegetariana", "Proteína", "Café da manhã"],
    )
    max_time = st.slider("Tempo máximo", 15, 45, 45)

filtered = [
    recipe
    for recipe in recipes
    if (category == "Todas" or recipe["category"] == category)
    and recipe["time"] <= max_time
    and (
        not search
        or search.lower() in recipe["name"].lower()
        or search.lower() in recipe["description"].lower()
    )
]

st.markdown(f"### Receitas encontradas · {len(filtered)}")

if filtered:
    for start in range(0, len(filtered), 3):
        columns = st.columns(3)
        for column, recipe in zip(columns, filtered[start:start + 3]):
            with column:
                st.markdown(f"""
                <div class="recipe-card">
                  <div style="font-size:2.2rem">{recipe["emoji"]}</div>
                  <h3>{recipe["name"]}</h3>
                  <p>{recipe["description"]}</p>
                  <span class="tag">{recipe["category"]}</span>
                  <span class="tag">⏱️ {recipe["time"]} min</span>
                  <span class="tag">{recipe["level"]}</span>
                </div>
                """, unsafe_allow_html=True)
else:
    st.info("Nenhuma receita encontrada com esses filtros.")
