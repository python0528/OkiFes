
import os
from getpass import getpass

from app import app
from models import db, User


def make_admin():

    print("=== 管理者権限設定 ===")

    # 環境変数から確認文字列を取得
    confirmation_key = os.environ.get("ADMIN_CONFIRMATION_KEY")

    if not confirmation_key:
        print("確認用の環境変数が設定されていません。")
        return

    # 確認文字列を非表示で入力
    confirmation = getpass(
        "管理者設定用の確認文字列を入力してください: "
    )

    if confirmation != confirmation_key:
        print("確認に失敗しました。処理を中止します。")
        return

    # 管理者にするユーザー名
    username = input(
        "管理者に設定するユーザー名を入力してください: "
    ).strip()

    if not username or len(username) > 100:
        print("ユーザー名が正しくありません。")
        return

    try:
        user = User.query.filter_by(
            username=username
        ).first()

        if user is None:
            print("ユーザーが見つかりません。")
            return

        if user.is_admin:
            print("このユーザーは既に管理者です。")
            return

        answer = input(
            f"{username} を管理者に設定しますか？ (yes/no): "
        ).strip().lower()

        if answer != "yes":
            print("処理を中止しました。")
            return

        user.is_admin = True
        db.session.commit()

        print(f"{username} を管理者に設定しました。")

    except Exception:
        db.session.rollback()
        print("エラーが発生しました。処理を取り消しました。")
        raise


if __name__ == "__main__":

    with app.app_context():
        make_admin()
