import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # 実際の秘密鍵は自分で生成する
    SECRET_KEY = os.environ.get("SECRET_KEY", "replace-this-with-a-random-secret-key")

    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{os.path.join(BASE_DIR, 'database.db')}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")