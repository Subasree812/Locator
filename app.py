from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__, template_folder="templates")

client = MongoClient("mongodb+srv://KSRCT:KSRCTV2024@cluster17.3ly7x.mongodb.net/")
db = client["locator"]
persons_collection = db["persons"]


@app.route('/')
def home():
    return render_template("search.html")

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('query', '').strip().lower()
    if query:
        results = persons_collection.find({"name": {"$regex": query, "$options": "i"}})
        data = []
        for person in results:
            person_details = {
                "person_id": person["person_id"],
                "name": person["name"],
                "department": person["department"],
                "designation": person.get("designation", "N/A"),
                "area_of_expertise": person.get("area_of_expertise", "N/A"),
                "college": person["college"],
                "email": person.get("email", "N/A"),
                "phone": person["mobile_number"],
                "profile_pic": person.get("profile_pic", "")
            }
            data.append(person_details)
        return jsonify(data)
    return jsonify([])

@app.route('/api/person/<int:person_id>', methods=['GET'])
def get_person_details(person_id):
    person = persons_collection.find_one({"person_id": person_id})
    if person:
        data = {
            "person_id": person["person_id"],
            "name": person["name"],
            "department": person["department"],
            "designation": person.get("designation", "N/A"),
            "area_of_expertise": person.get("area_of_expertise", "N/A"),
            "college": person["college"],
            "email": person.get("email", "N/A"),
            "phone": person["mobile_number"],
            "profile_pic": person.get("profile_pic", "")
        }
        return jsonify(data)
    return jsonify({"error": "Person not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
