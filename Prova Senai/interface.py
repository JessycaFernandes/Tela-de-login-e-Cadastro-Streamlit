import streamlit as st
import pandas as pd
import funcoes

st.title('Cadastro de clientes')

# USUÁRIO DO LOGIN
usuarios_login = {
    'admin': '1234'
}

if 'autenticado' not in st.session_state:
    st.session_state.autenticado = False


# LOGIN
if not st.session_state.autenticado:

    st.subheader('Login')

    usuario = st.text_input('Usuário')
    senha = st.text_input('Senha', type='password')

    entrar = st.button('Entrar')

    if entrar:
        if usuario in usuarios_login and senha == usuarios_login[usuario]:

            st.session_state.autenticado = True
            st.rerun()

        else:
            st.error('Usuário ou senha inválidos!')


# SISTEMA
else:

    st.subheader('Cadastro de clientes')

    usuario_cliente = st.text_input('Usuário do cliente')
    senha_cliente = st.text_input('Senha do cliente', type='password')

    if st.button('Inserir cliente'):

        if usuario_cliente and senha_cliente:
            funcoes.inserirDados(usuario_cliente, senha_cliente)
            st.success('Cliente adicionado com sucesso!')
        else:
            st.error('Preencha todos os campos!')


    # LISTAR CLIENTES
    if st.button('Listar clientes'):

        dados = funcoes.listarDados()

        df = pd.DataFrame(
            dados,
            columns=['ID', 'Usuário', 'Senha']
        )

        st.subheader('Lista de clientes')
        st.table(df)


    # ALTERAR CLIENTE
    st.subheader('Alterar cadastro')

    id_alterar = st.number_input(
        'ID do cliente',
        min_value=1,
        step=1
    )

    novo_usuario = st.text_input('Novo usuário')
    nova_senha = st.text_input('Nova senha', type='password')

    if st.button('Alterar cadastro'):

        resultado = funcoes.alterarDados(
            id_alterar,
            novo_usuario,
            nova_senha
        )

        if resultado > 0:
            st.success('Cadastro atualizado!')
        else:
            st.error('Cliente não encontrado!')


    # EXCLUIR CLIENTE
    st.subheader('Excluir cadastro')

    id_excluir = st.number_input(
        'ID para excluir',
        min_value=1,
        step=1,
        key='id_excluir'
    )

    confirmar = st.checkbox('Confirmar exclusão')

    if st.button('Excluir cadastro'):

        if confirmar:
            resultado = funcoes.excluirDados(id_excluir)

            if resultado > 0:
                st.success('Cliente excluído!')
            else:
                st.error('Cliente não encontrado!')
        else:
            st.warning('Confirme a exclusão!')


    # SAIR
    if st.button('Sair'):

        st.session_state.autenticado = False
        st.rerun()