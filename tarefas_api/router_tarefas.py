from fastapi import APIRouter, HTTPException
from tarefas_api.models import Tarefa, TarefaAtualizada
from tarefas_api.storage import lista_tarefas, gerar_proximo_id

router = APIRouter(prefix="/tarefas", tags=["tarefas"])

@router.get('/')
def listar_tarefas():
    return lista_tarefas

@router.post('/', status_code=201)
def criar_tarefa(tarefa: Tarefa):
    nova_tarefa = {
        'id': gerar_proximo_id(),
        'nome': tarefa.nome,
        'prioridade': tarefa.prioridade,
        'concluida': tarefa.concluida
                   }
    lista_tarefas.append(nova_tarefa)
    return nova_tarefa

@router.get('/{tarefa_id}')
def buscar_tarefa(tarefa_id: int):
    for tarefa in lista_tarefas:
        if tarefa['id'] == tarefa_id:
            return tarefa

    raise HTTPException(status_code=404, detail='Tarefa não encontrada')


@router.patch('/{tarefa_id}')
def atualizar_tarefa(tarefa_id: int, dados: TarefaAtualizada):
    for tarefa in lista_tarefas:
        if tarefa['id'] == tarefa_id:
            atualizacao = dados.model_dump(exclude_unset=True)
            tarefa.update(atualizacao)
            return tarefa

    raise HTTPException(status_code=404, detail='Tarefa não encontrada')

@router.delete('/{tarefa_id)')
def deletar_tarefa(tarefa_id: int):
    for tarefa in lista_tarefas:
        if tarefa['id'] == tarefa_id:
            lista_tarefas.remove(tarefa)
            return

    raise HTTPException(status_code=404, detail='Tarefa não encontrada')

