
from app import app
from models import db, User


with app.app_context():

    username = input("管理者に設定するユーザー名を入力してください：")

    user = User.query.filter_by(username=username).first()

    if user is None:
        print("ユーザーが見つかりません。")

    elif user.is_admin:
        print("このユーザーは既に管理者です。")

    else:
        user.is_admin = True

        db.session.commit()

        print(f"{username} を管理者に設定しました。")
