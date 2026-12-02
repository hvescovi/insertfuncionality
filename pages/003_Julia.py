import streamlit as st
from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

st.set_page_config(page_title="Museu Virtual de Poesia", page_icon="📜", layout="wide")

class Base(DeclarativeBase):
    pass

class Poem(Base):
    __tablename__ = "poems"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    slug: Mapped[str] = mapped_column(String(220), nullable=False, unique=True, index=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="publicado")
    credit_type: Mapped[str] = mapped_column(String(50), nullable=False, default="autoral")
    source: Mapped[Optional[str]] = mapped_column(String(255), default="")
    rights_status: Mapped[str] = mapped_column(String(50), nullable=False, default="autoral")
    year_of_publication: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    translator: Mapped[Optional[str]] = mapped_column(String(200), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)

poem1 = Poem(
            title="Voz de Muitas Cidades",
            author= "Cecília Meireles",
            body='''Noite
            O vento passa pelo corredor
            como se escrevesse em silêncio
            meu nome nas janelas.
            Eu escuto a cidade
            respirando em versos.''',
            slug="voz-de-muitas-cidades",
            status="publicado",
            credit_type="autoral",
            source="Original",
            rights_status="autoral",
            year_of_publication=2024
        )

poem2 = Poem(
            title="Poema do Silêncio",
            author="AAAA",
            body='''Silêncio
            Não grita, não pesa,
            mas mora no fundo dos quartos
            que a vida deixa vazios.
            E, mesmo assim,
            ensina a ouvir.''',
            slug="poema-do-silencio",
            status="rascunho",
            credit_type="de-terceiro",
            source="Acervo comunitário",
            rights_status="dominio-publico"
        )

st.title("Galeria")
st.caption("Descubra poemas, autores e criações da comunidade.")

poems = [poem1, poem2]
if not poems:
    st.info("Nenhum poema encontrado.")
else:
    cols = st.columns(3)
    for index, poem in enumerate(poems):
        with cols[index % 3]:
            st.markdown(
                f"""
                <div style="padding: 1rem; border-radius: 12px; background: {'#f2f0ff' if index % 2 == 0 else '#ecfbff'}; border: 1px solid #d9d9d9; min-height: 220px;">
                    <h4>{poem.title}</h4>
                    <p><strong>{poem.author}</strong></p>
                    <p>{poem.body}</p>
                </div>
                """,
                unsafe_allow_html=True,
                )
# se clicar no botão de "Voltar"...
if st.button("Voltar"):
    # "vai" para a página inicial
    st.switch_page("Inicio.py")
