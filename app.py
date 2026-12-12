
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort
)

from flask_wtf.csrf import CSRFProtect

from functools import wraps

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from config import Config
from models import db, Event, User

import os


# ==================================
# Flaskアプリケーション設定
# ==================================

app = Flask(__name__)

app.config.from_object(Config)

# CSRF対策を有効化
csrf = CSRFProtect(app)

# Cookieのセキュリティ設定
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# HTTPS環境でのみ有効にする
app.config["SESSION_COOKIE_SECURE"] = (
    os.environ.get("HTTPS_ENABLED") == "1"
)

db.init_app(app)


# ==================================
# ログイン管理
# ==================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

login_manager.session_protection = "strong"


@login_manager.user_loader
def load_user(user_id):

    try:
        return db.session.get(User, int(user_id))

    except (ValueError, TypeError):
        return None


# ==================================
# 管理者権限チェック
# ==================================

def admin_required(func):

    @wraps(func)
    @login_required
    def decorated_view(*args, **kwargs):

        if not current_user.is_admin:
            abort(403)

        return func(*args, **kwargs)

    return decorated_view


# ==================================
# 入力チェック
# ==================================

def validate_event_form():

    title = request.form.get("title", "").strip()
    place = request.form.get("place", "").strip()
    date = request.form.get("date", "").strip()
    image = request.form.get("image", "").strip()

    if not title or not place or not date or not image:
        return None

    if len(title) > 100:
        return None

    if len(place) > 100:
        return None

    if len(date) > 50:
        return None

    # 画像ファイル名のチェック
    allowed_extensions = {
        ".png",
        ".jpg",
        ".jpeg",
        ".webp"
    }

    if os.path.basename(image) != image:
        return None

    if os.path.splitext(image)[1].lower() not in allowed_extensions:
        return None

    return {
        "title": title,
        "place": place,
        "date": date,
        "image": image
    }


# ==================================
# ホーム画面
# ==================================

@app.route("/")
def index():

    search_query = request.args.get("q", "").strip()

    if len(search_query) > 100:
        search_query = ""

    if search_query:

        events = Event.query.filter(
            (Event.title.contains(search_query)) |
            (Event.place.contains(search_query))
        ).all()

    else:

        events = Event.query.all()

    return render_template(
        "index.html",
        events=events,
        search_query=search_query
    )


# ==================================
# イベント一覧画面
# ==================================

@app.route("/events")
def event_list():

    search_query = request.args.get("q", "").strip()

    if len(search_query) > 100:
        search_query = ""

    if search_query:

        events = Event.query.filter(
            (Event.title.contains(search_query)) |
            (Event.place.contains(search_query))
        ).all()

    else:

        events = Event.query.all()

    return render_template(
        "event_list.html",
        events=events,
        search_query=search_query
    )


# ==================================
# イベント詳細画面
# ==================================

@app.route("/event/<int:event_id>")
def event_detail(event_id):

    event = Event.query.get_or_404(event_id)

    return render_template(
        "event_detail.html",
        event=event
    )


# ==================================
# イベント登録（管理者限定）
# ==================================

@app.route("/create", methods=["GET", "POST"])
@admin_required
def create_event():

    if request.method == "POST":

        data = validate_event_form()

        if data is None:

            flash("入力内容を確認してください。", "error")

            return render_template("create_event.html")

        new_event = Event(**data)

        db.session.add(new_event)
        db.session.commit()

        flash("イベントを登録しました。", "success")

        return redirect(url_for("index"))

    return render_template("create_event.html")


# ==================================
# イベント編集（管理者限定）
# ==================================

@app.route("/edit/<int:event_id>", methods=["GET", "POST"])
@admin_required
def edit_event(event_id):

    event = Event.query.get_or_404(event_id)

    if request.method == "POST":

        data = validate_event_form()

        if data is None:

            flash("入力内容を確認してください。", "error")

            return render_template(
                "edit_event.html",
                event=event
            )

        event.title = data["title"]
        event.place = data["place"]
        event.date = data["date"]
        event.image = data["image"]

        db.session.commit()

        flash("イベントを更新しました。", "success")

        return redirect(
            url_for("event_detail", event_id=event.id)
        )

    return render_template(
        "edit_event.html",
        event=event
    )


# ==================================
# イベント削除（管理者限定）
# ==================================

@app.route("/delete/<int:event_id>", methods=["POST"])
@admin_required
def delete_event(event_id):

    event = Event.query.get_or_404(event_id)

    db.session.delete(event)
    db.session.commit()

    flash("イベントを削除しました。", "success")

    return redirect(url_for("index"))


# ==================================
# ログイン
# ==================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        password = request.form.get(
            "password", ""
        )

        if not username or not password:

            flash("ユーザー名とパスワードを入力してください。", "error")

            return render_template("login.html")

        user = User.query.filter_by(
            username=username
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            flash("ログインしました。", "success")

            return redirect(url_for("index"))

        flash(
            "ユーザー名またはパスワードが正しくありません。",
            "error"
        )

    return render_template("login.html")


# ==================================
# ログアウト
# ==================================

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    flash("ログアウトしました。", "success")

    return redirect(url_for("index"))


# ==================================
# 新規ユーザー登録
# ==================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        password = request.form.get(
            "password", ""
        )

        if not username or not password:

            flash("必要事項を入力してください。", "error")

            return render_template("register.html")

        if len(username) > 100:

            flash("ユーザー名は100文字以内にしてください。", "error")

            return render_template("register.html")

        if len(password) < 10:

            flash("パスワードは10文字以上にしてください。", "error")

            return render_template("register.html")

        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user:

            flash("このユーザー名は既に使用されています。", "error")

            return render_template("register.html")

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("ユーザー登録が完了しました。", "success")

        return redirect(url_for("login"))

    return render_template("register.html")


# ==================================
# アプリケーション起動
# ==================================

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

        # 初期イベント登録
        if Event.query.count() == 0:

            initial_events = [

                Event(
                    title="全島エイサーまつり",
                    place="沖縄市",
                    date="2026年8月22日",
                    image="eisa.png"
                ),

                Event(
                    title="海中道路ナイトマーケット",
                    place="うるま市",
                    date="2026年9月6日",
                    image="night_market.png"
                ),

                Event(
                    title="美ら海花火大会",
                    place="本部町",
                    date="2026年10月18日",
                    image="fireworks.png"
                )

            ]

            db.session.add_all(initial_events)

            db.session.commit()

    # デバッグモードは無効
    app.run(debug=False)
