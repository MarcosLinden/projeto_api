lista_tarefas: list[dict] = []
lista_usuarios: list[dict] = []
_proximo_id = 1
_id_usuario = 1

def gerar_proximo_id() -> int:
   global _proximo_id
   id_atual = _proximo_id
   _proximo_id += 1
   return id_atual


def gerar_id_usuario() -> int:
   global _id_usuario
   id_atual = _id_usuario
   _id_usuario += 1
   return id_atual
