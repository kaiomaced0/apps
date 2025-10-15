from flask import Flask, render_template, request, jsonify, session
import random
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Lista de lugares
LUGARES = [
    "Avião", "Banco", "Praia", "Cassino", "Catedral",
    "Circo", "Corporação", "Cruzeiro", "Embaixada", "Estação de Trem",
    "Escola", "Fábrica", "Hospital", "Hotel", "Base Militar",
    "Estação Espacial", "Navio Pirata", "Delegacia de Polícia",
    "Restaurante", "Universidade", "Supermercado", "Teatro",
    "Parque de Diversões", "Submarino", "Cinema"
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gerar-partida', methods=['POST'])
def gerar_partida():
    data = request.json
    jogadores_total = int(data.get('jogadores', 5))
    spyfalls_total = int(data.get('spyfalls', 1))
    
    if jogadores_total < 3:
        return jsonify({'error': 'Precisa de pelo menos 3 jogadores!'}), 400
    
    if spyfalls_total >= jogadores_total:
        return jsonify({'error': 'Número de Spyfalls deve ser menor que o total de jogadores!'}), 400
    
    if spyfalls_total < 1:
        return jsonify({'error': 'Precisa de pelo menos 1 Spyfall!'}), 400
    
    # Escolher lugar aleatório
    lugar_escolhido = random.choice(LUGARES)
    
    # Criar lista de papéis
    papeis = ["Spyfall"] * spyfalls_total + [lugar_escolhido] * (jogadores_total - spyfalls_total)
    random.shuffle(papeis)
    
    # Salvar na sessão
    session['papeis'] = papeis
    session['jogadores_total'] = jogadores_total
    session['spyfalls_total'] = spyfalls_total
    session['jogador_atual'] = 0
    
    return jsonify({
        'success': True,
        'jogadores_total': jogadores_total,
        'spyfalls_total': spyfalls_total
    })

@app.route('/ver-jogador/<int:numero>')
def ver_jogador(numero):
    papeis = session.get('papeis', [])
    
    if numero < 1 or numero > len(papeis):
        return jsonify({'error': 'Jogador inválido!'}), 400
    
    papel = papeis[numero - 1]
    
    return jsonify({
        'jogador': numero,
        'papel': papel,
        'is_spyfall': papel == "Spyfall",
        'total_jogadores': session.get('jogadores_total', 0)
    })

@app.route('/reset')
def reset():
    session.clear()
    return jsonify({'success': True})

if __name__ == '__main__':
    print("🕵️ Spyfall rodando em http://localhost:5000")
    print("Pressione Ctrl+C para parar o servidor")
    app.run(debug=True, host='0.0.0.0', port=5000)
