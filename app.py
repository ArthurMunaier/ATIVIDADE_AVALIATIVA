from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    db.init_app(app)

    from controllers.cinema_controller import cinema
    app.register_blueprint(cinema)

    with app.app_context():
        from models.filme import Filme
        from models.sala import Sala
        from models.sessao import Sessao

        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)