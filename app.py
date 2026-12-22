import os

from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required

from config import Config
from models import db, User
from extensions import socketio
from routes.auth import auth_bp
from routes.equipment import equipment_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    login_manager = LoginManager(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    app.register_blueprint(auth_bp)
    app.register_blueprint(equipment_bp)

    @app.get("/")
    def index():
        from flask_login import current_user
        return redirect(
            url_for(
                "dashboard"
                if current_user.is_authenticated
                else "auth.login"
            )
        )

    @app.get("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html")

    with app.app_context():
        db.create_all()

        admin_username = os.environ.get("ADMIN_USERNAME", "admin")
        admin_password = os.environ.get("ADMIN_PASSWORD")

        existing_user = User.query.filter_by(
            username=admin_username
        ).first()

        if not existing_user:
            if not admin_password:
                raise RuntimeError(
                    "Set the ADMIN_PASSWORD environment variable "
                    "to create the initial admin account."
                )

            user = User(username=admin_username)
            user.set_password(admin_password)

            db.session.add(user)
            db.session.commit()

    return app


app = create_app()
socketio.init_app(app)


if __name__ == "__main__":
    socketio.run(
        app,
        host="0.0.0.0",
        port=5000,
        debug=False
    )
