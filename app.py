from flask import Flask
from model.employee_model import db  
from controller.employee_controller import employee_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employee.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(employee_bp, url_prefix="/employee")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
