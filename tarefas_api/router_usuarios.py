from fastapi import APIRouter, HTTPException
from tarefas_api.models import Usuario, UsuarioAtualizar
from tarefas_api.storage import lista_usuarios, gerar_id_usuario

router = APIRouter(prefix='/Usuarios', tags=['usuarios'])

@router.get('/')
def home():
    return {'mensagem': 'Bem vindo, usuário'}

@router.post('/')
def criar_usuario(usuario = Usuario):
    novo_usuario = {'id': gerar_id_usuario(),
                    'nome': usuario.nome,
                    'idade': usuario.idade}
    lista_usuarios.append(novo_usuario)
    return novo_usuario

@router.get('/')
def listar_usuarios():
    return lista_usuarios

@router.get('/{id_usuario}')
def buscar_usuario(id: int):
    for usuario in lista_usuarios:
        if usuario['id'] == id:
            return usuario

    return HTTPException(status_code=404, detail='Usuário não encontrado')

@router.delete('/{id_usuario}')
def deletar_usuario(id: int):
    for usuario in lista_usuarios:
        if usuario['id'] == id:
            lista_usuarios.remove(usuario)
            return 'Usuário removido'
    raise HTTPException(status_code=404, detail='Usuário não encontrado')

@router.patch('/{id_usuario}')
def atualizar_usuario(id: int, usuario_atualizado: UsuarioAtualizar):
    for usuario in lista_usuarios:
        if usuario['id'] == id:
            if usuario_atualizado.nome is not None:
                usuario['nome'] = usuario_atualizado.nome
            if usuario_atualizado.idade is not None:
                usuario['idade'] = usuario_atualizado.idade
            return usuario
    raise HTTPException(status_code=404, detail='Usuário não encontrado')
