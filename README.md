# ToDo App (FastAPI)
FastAPIを使用したToDo管理システムです。

## 主な機能
* **ユーザー管理**: 新規ユーザーの登録およびユーザー情報の取得
* **認証・認可**: OAuth2とJWTトークンを用いたログイン認証、パスワードのハッシュ化
* **ToDoタスク管理**: タスクの作成、一覧表示、詳細取得、更新、削除（CRUD機能）

## セットアップ
### 必要ライブラリのインストール
以下のコマンドを実行して、必要なパッケージをインストールしてください。

pip install fastapi uvicorn sqlalchemy passlib[bcrypt] "python-jose[cryptography]" python-multipart

## 起動方法
uvicorn main:app --reload

起動後、ブラウザで http://127.0.0.1:8000/docs にアクセスすると、Swagger UIからAPIのテストが可能です。
