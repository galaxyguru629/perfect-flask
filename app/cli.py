import os

def create_model(name: str):
    folder = os.path.join(os.path.dirname(__file__), "models")
    file_path = os.path.join(folder, f"{name.lower()}.py")
    if os.path.exists(file_path):
        print(f"{file_path} already exists!")
        return

    template = f"""from app.extensions import db

class {name}(db.Model):
    __tablename__ = "{name.lower()}s"

    id = db.Column(db.Integer, primary_key=True)
"""
    with open(file_path, "w") as f:
        f.write(template)
    
    print(f"Created model {name} at {file_path}")
