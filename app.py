from flask import Flask, request, jsonify
from flask_cors import CORS
from data_store import profiles
import uuid

app = Flask(__name__)
CORS(app)


# ------------------ Register Profile ------------------
@app.route("/users/register", methods=["POST"])
def register_profile():
    data = request.get_json()

    # Generate profile_id if not provided
    profile_id = data.get("profile_id") or str(uuid.uuid4())
    data["profile_id"] = profile_id

    profiles[profile_id] = data

    return jsonify({
        "message": "Profile created successfully",
        "profile_id": profile_id,
        "user_id": data["user_id"]
       # "profile": data
    }), 201


# ------------------ Update Profile ------------------
@app.route("/users/<profile_id>", methods=["PUT"])
def update_profile(profile_id):
    if profile_id not in profiles:
        return jsonify({"error": "Profile not found"}), 404

    update_data = request.get_json()
    profile = profiles[profile_id]

    # Update contact_data
    if "contact_data" in update_data:
        profile["contact_data"] = update_data["contact_data"]

    # Update preference_data
    if "preference_data" in update_data:
        profile["preference_data"] = update_data["preference_data"]

    # Update profile_data
    if "profile_data" in update_data:
        profile["profile_data"] = update_data["profile_data"]

    # Mark profile completion
    profile["profile_completion"] = True

    profiles[profile_id] = profile

    return jsonify({
        "message": "Profile updated successfully",
        "profile_id": profile_id,
        "user_id": profile["user_id"],
        "updated_profile": profile
    }), 200


# ------------------ Get Profile Status ------------------
@app.route("/users/<profile_id>/status", methods=["GET"])
def get_profile_status(profile_id):
    if profile_id not in profiles:
        return jsonify({"error": "Profile not found"}), 404

    return jsonify(profiles[profile_id]), 200


# ------------------ Run Flask ------------------
if __name__ == "__main__":
    app.run(debug=True)
