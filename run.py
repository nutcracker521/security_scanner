from app import create_app

app = create_app()

print("APP ID:", id(app))


if __name__ == "__main__":
    app.run(debug=True)
