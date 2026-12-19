import flet as ft
import json
from pathlib import Path
from motor import verificar_nivel, criar_missao

# Roda codigo
# .\.venv\Scripts\python.exe interface.py

def main(page: ft.Page):
    page.scroll = "adaptive"
    # Função para atualizar o status do jogador
    def atualizar_status(e):
        nonlocal dados, missoes,jogador
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            jogador_atualizado = dados["jogador"]
            jogador = jogador_atualizado
            missoes = dados["missoes"]
            texto_xp.value = f"XP: {jogador_atualizado['xp']} / {jogador_atualizado['proximo_nivel']}"
            barra_xp.value = jogador_atualizado["xp"] / jogador_atualizado["proximo_nivel"]
            texto_nivel.value = f"Nivel: {jogador_atualizado['nivel']}"
            texto_titulo.value = f"Titulo: {jogador_atualizado['titulo']}"
            texto_nome.value = f"Nome: {jogador_atualizado['nome']}"
            atualizar_quadro()  # Atualiza o quadro da missão com os dados atualizados
    
    page.title = "Life-Quest"
    
    # Carrega os dados do jogador a partir do arquivo JSON
    caminho = Path(__file__).resolve().parent / "save.json"
    indice = 0
    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        jogador = dados["jogador"]
        missoes = dados["missoes"]
        print(f"Nome do jogador: {jogador['nome']}")
    
    # Função que exibira as missões do jogador
    def atualizar_quadro():
        missao = missoes[indice]
        texto_missao.value = f"Missão: {missao['nome']}" # Aqui você pode atualizar o texto da missão com base no índice atual
        texto_descricao.value = f"Descrição: {missao['descricao']}" # Aqui você pode atualizar o texto da descrição com base no índice atual
        texto_recompensa.value = f"Recompensa: {missao['recompensa']}" # Aqui você pode atualizar o texto da recompensa com base no índice atual
        texto_status.value = f"Status: {missao['status']}" # Aqui você pode atualizar o texto do status com base no índice atual
        texto_progresso.value = f"Progresso: {missao['progresso']} / {missao['meta']} {missao['unidade']}" # Aqui você pode atualizar o texto do progresso com base no índice atual
    
    # Função para atualizar o status da missão
    def atualizar_status_missao():
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo)


    # Função para ir para a próxima missão
    def proxima_missao(e):
        nonlocal indice  # Declara que a variável 'indice' é não local para poder modificá-la
        if indice < len(missoes) - 1:
            indice += 1
            atualizar_quadro()


    # Funçãp para ir para a missão anterior
    def missao_anterior(e):
        nonlocal indice  # Declara que a variável 'indice' é não local para poder modificá-la
        if indice > 0:
            indice -= 1
            atualizar_quadro()
            
    # Função para iniciar a missão
    def iniciar_missao(e):
        nonlocal indice  # Declara que a variável 'indice' é não local para poder modificá-la
        missao = missoes[indice]
        
        if missao["status"] == "nao iniciada":
            print(f"Iniciando missão: {missao['nome']}")
            missao["status"] = "em andamento"
            atualizar_status_missao()
            atualizar_quadro()
        elif missao["status"] == "em andamento":
            print(f"Missão {missao['nome']} já está em andamento.")
        elif missao["status"] == "concluida":
            print(f"Missão {missao['nome']} já foi concluída.")
        
    
    
    # Função ara registrar o progresso da missão
    def registrar_progresso(e):
        nonlocal indice, jogador, missoes  # Declara que as variáveis 'indice', 'jogador' e 'missoes' são não locais para poder modificá-las
        missao = missoes[indice]
        if missao["status"] == "nao iniciada":
            print(f"Não é possível registrar progresso. A missão {missao['nome']} ainda não foi iniciada.")
        elif missao["status"] == "concluida":
            print(f"Não é possível registrar progresso. A missão {missao['nome']} já foi concluída.")
        else:
            quantidade = campo_progresso.value
            print("A quantidade digitada foi:", quantidade)
            if quantidade.isdigit() and int(quantidade) > 0:
                quantidade = int(quantidade)
                missao["progresso"] += quantidade
                if missao["progresso"] >= missao["meta"]:
                    missao["progresso"] = missao["meta"]
                    jogador["xp"] += missao["recompensa"]
                    verificar_nivel(jogador)  # Verifica se o jogador subiu de nível após ganhar XP
                    missao["status"] = "concluida"
                atualizar_status_missao()
                atualizar_status(e)
                
    
    # Função para criar uma nova missão
    def criar_nova_missao(e):
        
        def apagar_campo_erro(e):
            if e.control.error is not None:
                e.control.value = ""
                e.control.error = None
                e.control.update()
        
        
        campo_nome = ft.TextField(label="Nome da Missão", width=300, color="white", text_align=ft.TextAlign.START, border_color="#f0b41a", focused_border_color="#f0b41a", on_click=apagar_campo_erro)
        campo_descricao = ft.TextField(label="Descrição da Missão", width=400, color="white", text_align=ft.TextAlign.START, border_color="#f0b41a", focused_border_color="#f0b41a", on_click=apagar_campo_erro)
        campo_meta = ft.TextField(label="Meta da Missão", width=200, color="white", text_align=ft.TextAlign.START, keyboard_type=ft.KeyboardType.NUMBER, border_color="#f0b41a", focused_border_color="#f0b41a", on_click=apagar_campo_erro)
        campo_unidade = ft.TextField(label="Unidade da Missão", width=200, color="white", text_align=ft.TextAlign.START, border_color="#f0b41a", focused_border_color="#f0b41a", on_click=apagar_campo_erro)
        campo_recompensa = ft.TextField(label="Recompensa da Missão", width=200, color="white", text_align=ft.TextAlign.START, keyboard_type=ft.KeyboardType.NUMBER, border_color="#f0b41a", focused_border_color="#f0b41a", on_click=apagar_campo_erro)
        
        def salvar_missao(e):
            nome = campo_nome.value
            descricao = campo_descricao.value
            meta = campo_meta.value
            unidade = campo_unidade.value
            recompensa = campo_recompensa.value
            
            if not nome:
                campo_nome.error = "O nome da missão é obrigatório."
                campo_nome.update()
                return
            if not meta.isdigit() or int(meta) <= 0:
                campo_meta.error = "A meta deve ser um número positivo."
                campo_meta.update() # Atualiza o campo para mostrar o erro
                return
            if not unidade:
                campo_unidade.error = "A unidade da missão é obrigatória."
                campo_unidade.update() # Atualiza o campo para mostrar o erro
                return
            if not recompensa.isdigit() or int(recompensa) <= 0:
                campo_recompensa.error = "A recompensa deve ser um número positivo."
                campo_recompensa.update() # Atualiza o campo para mostrar o erro
                return
            
            
            
            nova_missao =  criar_missao(nome, descricao, int(meta), unidade, int(recompensa))
            missoes.append(nova_missao) # Adiciona a nova missão à lista de missões em forma de dicionário
            atualizar_status_missao() # Salva a nova missão no arquivo JSON
            atualizar_quadro() # Atualiza o quadro da missão com a nova missão
            
            
            
        
        botao_salvar = ft.Button(
            content=ft.Text("Salvar Missão"), bgcolor="#b8801b",
            on_click= salvar_missao
        )
        
        
        # Container da nova missão
        container_nova_missao = ft.Container(
            content=ft.Column(
                controls=[
                    campo_nome,
                    campo_descricao,
                    campo_meta,
                    campo_unidade,
                    campo_recompensa,
                    botao_salvar
                ]
            )
        )
        
        page.add(container_nova_missao)
        

    
    # Campo de entrada para progresso
    campo_progresso = ft.TextField(label="Progresso", width=200, color="#f4ede4", text_align=ft.TextAlign.CENTER, keyboard_type=ft.KeyboardType.NUMBER, border_color="#f0b41a", focused_border_color="#f0b41a")
    
    progresso_xp = jogador["xp"] / jogador["proximo_nivel"]  # Calcula o progresso do XP em relação ao próximo nível
    texto_xp = ft.Text(f"XP: {jogador['xp']} / {jogador['proximo_nivel']}", color="#a89cb3", size=14)
    barra_xp = ft.ProgressBar(value=progresso_xp, color="#f0b41a", bgcolor="#2a2238", bar_height=10, border_radius=8)
    texto_nivel = ft.Text(f"Nivel: {jogador['nivel']}", color="#f4ede4")
    texto_titulo = ft.Text(f"Titulo: {jogador['titulo']}", color="#f4ede4")
    texto_nome = ft.Text(f"Nome: {jogador['nome']}", color="#f4ede4")
    texto_progresso = ft.Text(
        f"Progresso: {missoes[indice]['progresso']} / {missoes[indice]['meta']} {missoes[indice]['unidade']}", color="#f4ede4"
    )
        
        
    container = ft.Container(
        content=ft.Column(
            controls=[
                texto_nome,
                texto_titulo,
                texto_nivel,
                texto_xp,
                barra_xp
                ]), width=350, bgcolor="#181226", padding=16, border_radius=12) # Adiciona o container com informações do jogador
    
    
    
    # Variaveis da missão
    texto_missao = ft.Text(f"Missão: {missoes[indice]['nome']}", color="#f4ede4")
    texto_descricao = ft.Text(f"Descrição: {missoes[indice]['descricao']}", color="#f4ede4")
    texto_recompensa = ft.Text(f"Recompensa: {missoes[indice]['recompensa']}", color="#f4ede4")
    texto_status = ft.Text(f"Status: {missoes[indice]['status']}", color="#f4ede4")
    
    
    
    container_missoes = ft.Container(
        content=ft.Column(
            controls=[
                texto_missao,
                texto_descricao,
                texto_recompensa,
                texto_status,
                texto_progresso,
                campo_progresso
                
            ]), width=350, bgcolor="#181226", padding=16, border_radius=12) # Adiciona o container com informações da missão
    
    
    
    
    botao = ft.Button(
        content=ft.Text("Atualizar Status"), bgcolor="#b8801b",
        on_click=atualizar_status
    )
    
    botao_proxima = ft.Button(
        content=ft.Text("Proxima Missão"), bgcolor="#b8801b",
        on_click=proxima_missao
    )
    
    botao_anterior = ft.Button(
        content=ft.Text("Missão Anterior"), bgcolor="#b8801b",
        on_click=missao_anterior
    )
    
    botao_iniciar = ft.Button(
        content=ft.Text("Iniciar Missão"), bgcolor="#b8801b",
        on_click=iniciar_missao
    )
 
    
    
    botao_registrar = ft.Button(
        content=ft.Text("Registrar Progresso"), bgcolor="#b8801b",
        on_click=registrar_progresso
    )
    
    botao_nova_missao = ft.Button(
        content=ft.Text("Nova Missão"), bgcolor="#b8801b",
        on_click=criar_nova_missao
    )
    
    
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0e0b14"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER # Alinhamento horizontal centralizado
    page.add(ft.Text("⚔️ LIFE QUEST", size=32, weight=ft.FontWeight.BOLD, color="#f0b41a")) # Adiciona o título do jogo
    page.add(container) # Adiciona o container à página
    page.add(container_missoes) # Adiciona o container de missões à página
    page.add(botao) # Adiciona o botão à página
    page.add(ft.Row(controls=[botao_anterior, botao_iniciar, botao_proxima, botao_registrar, botao_nova_missao], alignment=ft.MainAxisAlignment.CENTER)) # Adiciona os botões de navegação das missões à página
ft.run(main)