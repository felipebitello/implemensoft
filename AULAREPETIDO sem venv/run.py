from app import create_app

app = create_app()

if __name__ == 'main':
    app.run(debug=True)

@hello_bp.route('/sobre')
def index():
    return "Salve seres humanos, suave? aqui quem fala é o maycon"