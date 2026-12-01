import streamlit as st

# configuração da página inicial:
# título e layout
st.set_page_config(page_title="Aplicação geral")

# título da página (H1)
st.title("Bem vindo!")
# texto mostrado na página
st.write("Aplicação colaborativa!")

# texto usando markdown
st.markdown("""
Várias pessoas contribuíram no
desenvolvimento desta aplicação ;-p
""")

# texto de informação
st.info("Visite uma das páginas ao lado.")