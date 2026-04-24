from domain.crianca import Crianca
from domain.brinquedo import Brinquedo
from domain.emprestimo import Emprestimo
from repositories.memory_db import db
from datetime import datetime

def criar_crianca(data):
    crianca = Crianca(id=data.id, nome=data.nome, idade=data.idade, responsavel=data.responsavel)
    db.criancas[crianca.id] = crianca
    return crianca

def listar_criancas():
    return list(db.criancas.values())

def criar_brinquedo(data):
    brinquedo = Brinquedo(
              nome = data.nome,
        categoria = data.categoria,
        faixa_etaria_minima = data.faixa_etaria_minima,
        disponivel = data.disponivel
    )
    db.brinquedos[brinquedo.id] = brinquedo
    return brinquedo

def listar_brinquedos():
    return list(db.brinquedos.values())

def buscar_brinquedo(id: int):
    return db.brinquedos.get(id)

def criar_emprestimo(data):
    crianca = db.criancas.get(data.crianca_id)
    brinquedo = db.brinquedos.get(data.brinquedo_id)

    if not crianca:
        raise ValueError("Criança não encontrada")
    if not brinquedo:
        raise ValueError("Brinquedo não encontrado")


    if crianca.bloqueada:
        raise ValueError("Criança está bloqueada por excesso de atrasos")


    if crianca.idade < brinquedo.faixa_etaria_minima:
        raise ValueError("Criança não tem a idade mínima para este brinquedo")


    if not brinquedo.disponivel:
        raise ValueError("Brinquedo não está disponível")

    emprestimos_ativos = [e for e in db.emprestimos.values() if e.crianca_id == crianca.id and e.status == "Emprestado"]
    if len(emprestimos_ativos) >= 2:
        raise ValueError("Criança já possui o limite máximo de 2 empréstimos ativos")

    emprestimo = Emprestimo(
        id=data.id,
        crianca_id=data.crianca_id,
        brinquedo_id=data.brinquedo_id,
        data_emprestimo=datetime.now().strftime("%Y-%m-%d"),
        data_devolucao_prevista=data.data_devolucao_prevista,
        status="Emprestado",
        multa=0.0
    )
    

    db.brinquedos[brinquedo.id] = Brinquedo(
        id=brinquedo.id,
        nome=brinquedo.nome,
        categoria=brinquedo.categoria,
        faixa_etaria_minima=brinquedo.faixa_etaria_minima,
        disponivel=False
    )
    
    db.emprestimos[emprestimo.id] = emprestimo
    return emprestimo

def listar_emprestimos(id: int = None):
    if id:
        return [db.emprestimos.get(id)] if db.emprestimos.get(id) else []
    return list(db.emprestimos.values())

def devolver_brinquedo(id: int):
    emprestimo = db.emprestimos.get(id)
    if not emprestimo or emprestimo.status == "Devolvido":
        return None
    
    data_hoje = datetime.now()
    data_hoje_str = data_hoje.strftime("%Y-%m-%d")
    
    try:
        prevista = datetime.strptime(emprestimo.data_devolucao_prevista, "%Y-%m-%d")
    except ValueError:
         raise ValueError("Formato de data prevista inválido. Use YYYY-MM-DD")
         
    dias_atraso = (data_hoje - prevista).days
    multa_total = 0.0
    atrasou = False
    
    if dias_atraso > 0:
        multa_total = float(dias_atraso * 2)
        atrasou = True


    novo_emprestimo = Emprestimo(
        id=emprestimo.id,
        crianca_id=emprestimo.crianca_id,
        brinquedo_id=emprestimo.brinquedo_id,
        data_emprestimo=emprestimo.data_emprestimo,
        data_devolucao_prevista=emprestimo.data_devolucao_prevista,
        data_devolucao_real=data_hoje_str,
        status="Devolvido",
        multa=multa_total
    )
    db.emprestimos[id] = novo_emprestimo

    brinquedo = db.brinquedos.get(emprestimo.brinquedo_id)
    if brinquedo:
        db.brinquedos[brinquedo.id] = Brinquedo(
            id=brinquedo.id,
            nome=brinquedo.nome,
            categoria=brinquedo.categoria,
            faixa_etaria_minima=brinquedo.faixa_etaria_minima,
            disponivel=True
        )

    if atrasou:
        crianca = db.criancas.get(emprestimo.crianca_id)
        if crianca:
            novos_atrasos = crianca.atrasos_acumulados + 1
            foi_bloqueada = novos_atrasos >= 3
            db.criancas[crianca.id] = Crianca(
                id=crianca.id,
                nome=crianca.nome,
                idade=crianca.idade,
                responsavel=crianca.responsavel,
                atrasos_acumulados=novos_atrasos,
                bloqueada=foi_bloqueada
            )
    
    return novo_emprestimo

def listar_emprestimos_por_crianca(crianca_id: int):
    return [e for e in db.emprestimos.values() if e.crianca_id == crianca_id]

def alterar_disponibilidade_brinquedo(id: int, disponivel: bool):
    brinquedo = db.brinquedos.get(id)
    if not brinquedo:
        return None

    novo_brinquedo = Brinquedo(
        id=brinquedo.id,
        nome=brinquedo.nome,
        categoria=brinquedo.categoria,
        faixa_etaria_minima=brinquedo.faixa_etaria_minima,
        disponivel=disponivel
    )
    db.brinquedos[id] = novo_brinquedo
    return novo_brinquedo



