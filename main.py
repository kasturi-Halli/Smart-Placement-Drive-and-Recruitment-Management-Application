from flask import Flask, request, jsonify, send_from_directory
from config.db import init_db
from services.placement_service import register_user, login_user, add_company, get_companies

app = Flask(__name__, static_folder="../frontend")

#Initialize DB
init_db()

# ---------------- FRONTEND ROUTES ---------------- #

@app.route("/")
def home():
    return send_from_directory("../frontend", "index.html")

@app.route("/sttd.html")
def student_page():
    return send_from_directory("../frontend", "sttd.html")

@app.route("/admi.html")
def admin_page():
    return send_from_directory("../frontend", "admi.html")

# # ---------------- AUTH APIs ---------------- # #

@app.route("/api/signup", methods=["POST"])
def signup():
    data = request.json
    register_user(data["email"], data["password"], data["role"])
    return jsonify({"message": "User registered successfully"})


@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    user = login_user(data["email"], data["password"], data["role"])

    if user:
        return jsonify({"success": True, "role": data["role"]})
    else:
        return jsonify({"success": False})

# ---------------- COMPANY APIs ---------------- #

@app.route("/api/company", methods=["POST"])
def create_company():
    data = request.json
    add_company(
        data["name"],
        data["role"],
        data["salary"],
        data["cgpa"],
        data["eligibility"]
    )
    return jsonify({"message": "Company added"})


@app.route("/api/companies", methods=["GET"])
def companies():
    data = get_companies()
    return jsonify([dict(row) for row in data])


# ---------------- RUN SERVER ---------------- #

if __name__ == "__main__":
    app.run(debug=True)


