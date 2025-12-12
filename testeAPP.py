# -*- coding: utf-8 -*-
"""
Created on Thu Dec 11 11:12:03 2025

@author: joses
"""
import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import matplotlib as mpl
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.axes3d import Axes3D
with st.sidebar:
    escolha = option_menu(
        "Menu", ["Iniciar","Editar","População","Equação","Enviar",],
        menu_icon="cast",
        icons=["house", "bar-chart", "search", "graph-up-arrow"],
        default_index=0
        )
if escolha == "Iniciar":
    st.title("Hello Jose!")
    df = pd.DataFrame({"X" : [1,2],"y" :[2,3]})
    st.write(df.describe())
    st.info("DESTAQUE 1")
    st.success("DESTAQUE 2")
    st.number_input("Preço", min_value=10, max_value=100, value=30, step=10)
    st.selectbox("Vendas", [1,6,9,78])
    st.slider("Satisfação",min_value=10,max_value=100,value=30, step=5)
    
if escolha=="População":
    st.title("População de algums cidades de Europa")
    s = pd.Series([909976, 8615246,2872086,2273305],name="População", index=["Estocolmo","Londres", "Roma", "Paris"])
    s
    fig, axes =plt.subplots(1, 4, figsize=(12,3))
    s.plot(ax=axes[0], kind='line', title='linha')
    s.plot(ax=axes[1], kind='bar', title='barra')
    s.plot(ax=axes[2], kind='box', title='box')
    s.plot(ax=axes[3], kind='pie', title='circular')
    st.pyplot(fig)
    st.write(s)
    
if escolha == "Editar":
    st.title("Ola Fernandes")
    x =np.linspace(-5,2,100)
    y1 = x**3 + 5*x*2 +10
    y2 = 3*x**2 +10*x
    y3=6*x +10
    fig, ax = plt.subplots()
    ax.plot (x, y1, color="blue",label="y(x)")
    ax.plot (x, y2, color="red",label="y'(x)")
    ax.plot (x, y3, color="green",label="y''(x)")
    ax.set_xlabel("tempo")
    ax.set_ylabel("espaço")
    ax.legend()
    st.pyplot(fig)
    st.write(x)
    
if escolha == "Equação":
    st.title("Equação Quadratica!")
    a =  st.slider("Satisfação",min_value=-4,max_value=4,value=1, step=1)
    x =np.linspace(-4,4,100)
    y1 = a*(x+1)*(x-1)
    fig, ax = plt.subplots()
    ax.plot (x, y1, color="blue",label="y(x)")
    ax.set_xlabel("tempo")
    ax.set_ylabel("espaço")
    ax.legend()
    st.pyplot(fig)
    
    
if escolha == "Enviar":

    st.title("Enviar email")
