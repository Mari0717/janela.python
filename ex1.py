# Importante biblioteca 
from tkinter import*

#Definido o objeto janela
janela = Tk()

#Tamanho da janela
janela.title ('Meu app')

#Tamanho da janela 
janela.geometry('500x500')

#lABEL
lblusuario = Label(janela, text='USUARIO:', font=('Arial Bold', 20))
lblusuario.pack()

txtUsuario = Entry (janela, text='', font=('Arial Bold', 20))
txtUsuario.pack()

#Label Senha
lblSenha = Label (janela, text='SENHA:', font=('Arial Bold', 20))
lblSenha.pack()

#Caixa de texto
txtSenha = Entry (janela, text= 'Login', font=('Aria Bold ', 20))
txtSenha.pack()
vSenha = txtSenha.get()

#Função do Botão
def login():
    vUsuario = txtUsuario.get()
    vSenha = txtSenha.get()
    
    if (vUsuario == 'Carol' and senha == '123'):
        lblResultado.config(text='ACESSO LIBERADO!')
    else:
        lblResultado.config(text='ACESSO NEGADO :(')
    
    lblResultado.pack()

#Criando um botão 
btnLogin= Button (janela, text= 'Login', font= ('Arial Bold', 20))
btnLogin.pack()

#Criando um Label de resultado
lblResultado = Label(janela, text= '', font=('Arial Bold', 20))
lblResultado.pack()




#Loop para manter a janela aberta
janela.mainloop()

