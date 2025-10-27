from flask import Flask, render_template

# ⚠️ Configure a data em que vocês se conheceram (Ano, Mês, Dia)
# Exemplo: 26 de Julho de 2025
DATA_INICIO = "Jul 26, 2025 00:00:00"

app = Flask(__name__)

@app.route('/')
def home():
    # Variáveis que serão usadas no HTML (substitua pelos nomes reais!)
    contexto = {
        'nome_do_amor': "Mayara Luiza",
        'data_inicio_js': DATA_INICIO
    }
    
    # Renderiza o arquivo HTML (index.html) e passa as variáveis
    return render_template('index.html', **contexto)

if __name__ == '__main__':
    # 'debug=True' permite que o site se atualize sozinho ao salvar
    app.run(debug=True)