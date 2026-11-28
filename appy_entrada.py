#Todo programa python deve ter em sua pasta o arquivo .venv. Para criar:
    #Ir na engrenagem abaixo, canto esquerdo, item "Command pallet" ou - diretamente -
        #  Ctrl+Shift+P;
    #Digitar, na barra que surgir, envi, clicar na primeia opção -
    # Python Create Envionment - e depois clicar na primeira opção, Quick Create Venv,
        #  e, assim, aguardar a criação do ambiente virtual, necessário para o projeto
        #  em questão.

#Criar sistema de acompanhamento para:
    #Notas;
    #Frequencia;
    #Comunicacao com o professor.
#Estudante nao podera editar nota e frequencia.

#Criar tela de acesso com:
    #Campo para nome de usuario;
    #Campo com senha em que sera obrigado uma letra maiuscula, 
        #numero e o minimo de 06 caracteres.
    #Criar fundo com auxilio de IA.

import streamlit as st
#import streamlit_authenticator as sa
import secrets
#import yaml
import pandas as pd
#import customtkinter as ctk
import sqlite3
import subprocess
#import tkinter as tk
import hashlib
import os
import re
import time
#from CTkMessagebox import CTkMessagebox
#from yaml.loader import SafeLoader
#from tkinter import messagebox, ttk
#from flask import Flask, render_template, request, redirect

container_login = st.empty()
with container_login.container():
    st.write('# SISTEMA DE FREQUÊNCIA E NOTAS')

conexao = sqlite3.connect('sistema.db')
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS USUÁRIOS (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL
)
""")
conexao.commit()

arquivo_estudantes = 'estudantes.txt'

if 'autenticada' not in st.session_state:
    st.session_state['autenticada'] = False
if 'usuaria_logada' not in st.session_state:
    st.session_state['usuaria_logada'] = ""
if 'usuaria_cadastrada' not in st.session_state:
    st.session_state['usuaria_cadastrada'] = {'admin': '1234'}

def gerar_hash_senha(senha):
    return hashlib.sha256(senha.encode('utf-8')).hexdigest()

menu = st.sidebar.selectbox('ÁREA DA(O) USUÁRIA(O)', ['Escolha uma opção', 'Login', 'Cadastro'])

if menu == 'Escolha uma opção':
    st.subheader('BEM-VINDA(O)!')  

def login():
    if menu == 'Login':
        st.subheader('FAÇA SEU LOGIN')
        usuario = st.text_input('Usuária(o)')
        senha = st.text_input('Senha', type='password')

        if st.button('Entrar', use_container_width=False):
            users = st.session_state['usuaria_cadastrada']
            if not usuario or not senha:
                st.warning('Gentileza, preencher todos os campos!')
            if usuario in users and users[usuario] == senha:                
                st.session_state['autenticada'] = True
                st.session_state['usuaria_logada'] = usuario  
                st.rerun()     
            else:                
                st.error('Usuária(o) ou senha inválidos')
                                
# def cadastro():          
if menu == 'Cadastro':
    st.subheader('CRIAR NOVA CONTA')
    novo_usuario = st.text_input('Nova(o) usuária(o)').strip()
    nova_senha = st.text_input('Nova senha', type='password',placeholder='A senha deve ter no mínimo: 06 (seis) caracteres, 01 (uma) letra maiúscula e, 01 (um) número.').strip()
    confirma_senha = st.text_input('Confirme a senha', type='password').strip()

    #arquivo_controle = '.janela_exibida'
    # janela = ctk.CTk()
    # cor_fundo = "#242424"
    # janela.title('AVISO')
    # janela.geometry(f'300x200')
    # janela.attributes('-topmost', True)
    # label_texto = tk.Label(janela, text='   A senha deve ter no mínimo: 06 (seis) \n caracteres, 01 (uma) letra maiúscula e, \n 01 (um) número.', font=('arial', 12), bg=cor_fundo, fg='green')
    # label_texto.pack(pady=(50, 25))
    # def sair():
    #     janela.quit()
    #     janela.destroy()
    # btn = ctk.CTkButton(janela, text='Ciente',command=sair)
    # btn.pack(pady=5)
    # janela.mainloop()

# streamlit run appy_entrada.py

    if st.button('Cadastrar', use_container_width=False):
        #senha_hash = gerar_hash_senha(senha)
        if os.path.exists(arquivo_estudantes):
            with open(arquivo_estudantes, 'r', encoding='utf-8') as f:
                for linha in f:
                    partes = linha.strip().split(':')
                    if partes and partes[0] == novo_usuario:
                        st.warning('Esta(e) usuária(o) já existe!')
                if not novo_usuario:
                    st.warning('Gentileza, preencher o campo "Nova(o) usuária(o)"')
                if len(nova_senha) < 5:
                    st.warning('A senha deve ter - ao menos - 06 (seis) caracteres!')
                if not any(nova_senha.islower() for nova_senha in nova_senha):
                    st.warning('A senha deve ter - ao menos - 01 (uma) letra maiúscula!')
                if not re.search(r"\d", nova_senha):
                    st.warning('A senha deve ter - ao menos - 01 (um) número!')
                elif nova_senha != confirma_senha:
                    st.warning('As senhas não coincidem!')
                else:
                    st.session_state['usuaria_cadastrada'][novo_usuario] = nova_senha
                    st.success('Cadastro realizado com sucesso! Agora escolha a opção "Login".')
    
def logout():
        st.session_state['autenticada'] = False
        st.rerun()

pagina_login = st.Page(login, title='Login')
pagina_logout = st.Page(logout, title='Sair')
pagina_estudante = st.Page('page/area_estudante.py')

if st.session_state['autenticada']:  
    st.markdown(
                    """
                    <style>
                        [data-testid="stSidebar"] {display: none;}
                        [data-testid="collapsedControl"] {display: none;}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )   
    container_login.empty()
    pg = st.navigation([pagina_estudante])

    st.markdown(
        """
    <style>
    div[data-testid="stToast"] {
        background-color: #123322;
        color: turquoise;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )

    st.toast('Login realizado com sucessso!')
    st.write('# Bem-vinda(o) ao seu espaço de filosofia')
    df = pd.read_excel('NOTAS.xls')
    st.dataframe(df)
    #st.markdown('<br>' * 10, unsafe_allow_html=True)
    col1, col2, col3 = st.columns([4, 2, 4])
    with col2:
        st.button('Sair', on_click=logout, use_container_width=True)
else:    
    pg = st.navigation([pagina_login])    
pg.run()
