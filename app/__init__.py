from flask import Flask
import os


def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    # Configuration basique
    app.config['JSON_AS_ASCII'] = False
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')

    # Initialiser le moteur RAG minimal
    # data_path = os.path.join(os.path.dirname(__file__), 'data', 'knowledge_base.json')
    # app.rag_engine = RAGEngine(data_path=data_path)

    # Enregistrer les routes
    from .routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    return app


