
from sqlalchemy import inspect, text

from app import app
from models import db


with app.app_context():

    inspector = inspect(db.engine)

    columns = [
        column["name"]
        for column in inspector.get_columns("user")
    ]

    if "is_admin" not in columns:

        db.session.execute(
            text(
                "ALTER TABLE user "
                "ADD COLUMN is_admin BOOLEAN NOT NULL DEFAULT 0"
            )
        )

        db.session.commit()

        print("管理者権限の列を追加しました。")

    else:

        print("管理者権限の列は既に存在しています。")

