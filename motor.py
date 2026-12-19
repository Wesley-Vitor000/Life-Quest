# MOTOR ONDE TERÁ AS REGRAS DO APP



# Titulos Life Quest
titulos = {
    1: "Plebeu da Primeira Jornada",
    10: "Aventureiro dos Caminhos Selvagens",
    20: "Guerreiro de Sangue e Aço",
    30: "Cavaleiro do Juramento Antigo",
    40: "Guardião das Terras Sagradas",
    50: "Herói das Grandes Batalhas",
    60: "Campeão da Coroa Dourada",
    70: "Mestre das Mil Jornadas",
    80: "Lorde das Terras Conquistadas",
    90: "Soberano do Último Reino",
    100: "Lenda Além do Tempo"
}



# Função para verificar se o jogador subiu de nível
def verificar_nivel(jogador):
    xp_atual = jogador["xp"]

    while xp_atual >= jogador["proximo_nivel"]:
        jogador["nivel"] += 1
        print(f"Parabéns! Você subiu para o nível {jogador['nivel']}!")
        
        if jogador["nivel"] in titulos:
            jogador["titulo"] = titulos[jogador["nivel"]]        
            print(f"🏆 Novo título conquistado!\n⚔️ {jogador['titulo']}")
            
        xp_restante = xp_atual - jogador["proximo_nivel"]
        xp_atual = xp_restante
        jogador["xp"] = xp_atual
        jogador["proximo_nivel"] = int(
        jogador["proximo_nivel"] * 1.5)  # Aumenta a meta para o próximo nível
        print(f"Requisito para o próximo nível: {jogador['proximo_nivel']} XP")


# Função para criar novas missões
def criar_missao(nome, descricao, meta, unidade, recompensa):
    
    # Dicionário da nova missão
    nova_missao = {
        "nome": nome,
        "descricao": descricao,
        "meta": meta,
        "progresso": 0,
        "unidade": unidade,
        "recompensa": recompensa,
        "status": "nao iniciada"
    }
    
    return nova_missao
    