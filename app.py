#Para criar uma API precisamos ter isso 
#API - é um lugar para disponibilizar recrusos e/ou funcionalidades
#1. Objetivo - Criar uma API que disponibiliza a consulta, criação,edição e exclusão de livros 
#2.URL Base - nesse exercício será o localhost.com
#3. Endpoints - O endereço em que a pessoa precisa digitar para chamar uma ferramenta como o Postman, que estou usando nesse exemplo,para fazer alguma opreação, pegar , criar , deletar, etc
    # - localhost/livros (GET) - pegar todos os livros
    # - localhost/livros (POST) - Criar novos livros
    # - localhost/livros/id (GET) - Pegar um livro específico, por ID
    # - localhost/livro/id (GET) - Modificar um livro
    # -´localhost/livro/id (DELETE) - Deletar um livro por ID
#4. Quais Recursos(disponibilizados) - Livros

from flask import Flask,jsonify,request
#Flask é o servidor que usaremos para fazer a API
#jsonfy é a biblioteca para suportar arquivos do formato json(formato dos arquivos da API)
#request biblioteca para acessar os dados que estão indo e vindo 

#Criando uma aplicação Flask(flask é o servidor) com o nome desse arquivo que estou mexendo
app = Flask(__name__)

livros = [
        {
           'id': 1,
           'título': 'O Senhor dos Anéis - A Sociedade do Anel',
           'autor':'J.R.R Tolkien'
          },
          {
            'id':2,
            'título': 'Harry Potter e a Pedra Filosofal',
            'autor': 'J.K Howling'
          },
          {
            'id':3,
            'título': "Hábitos Atômicos",
            'autor': 'James Clear'
          }  
]

#Agora precisamos criar uma API que faça:
#Consultar (todos) - uma função que retorne algo 

@app.route('/livros',methods=['GET'])
def obter_livros():
    return jsonify(livros)

#Consultar(id)
@app.route('/livros/<int:id>',methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)
#Editar
@app.route('/livros/<int:id>',methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
#criar
@app.route('/livros',methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)
    
    return jsonify(livros)

#Excluir
@app.route('/livros/<int:id>',methods=['DELETE'])
def excluir_livro(id):
    for indice,livro in enumerate(livros):
      if livro.get('id') == id:
        del livros[indice]
    
    return jsonify(livros)
app.run(port=5000,host='localhost',debug=True)

