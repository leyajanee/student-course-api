import os
from flask import Flask, jsonify
from flask_cors import CORS

# Define the Flask application object named 'app'
app = Flask(__name__)

# Enable CORS for all routes (suitable for classroom demos and frontend integration)
CORS(app)

# Fictional sample data stored in memory (read-only, no database)
COURSES = [
    {
        "id": 1,
        "code": "SIA101",
        "name": "System Integration and Architecture 1",
        "description": "Introduction to enterprise architectures, API integration patterns, and middleware fundamentals."
    },
    {
        "id": 2,
        "code": "WEB202",
        "name": "Web Systems and Technologies",
        "description": "Covers HTTP protocols, RESTful web services, frontend-backend communication, and cloud deployment."
    },
    {
        "id": 3,
        "code": "DBS201",
        "name": "Information Management and Databases",
        "description": "Focuses on relational data modeling, SQL querying, normalization, and data integrity principles."
    },
    {
        "id": 4,
        "code": "NET105",
        "name": "Computer Networks and Security",
        "description": "Explores TCP/IP networking, DNS, HTTPS, routing basics, and securing networked applications."
    },
    {
        "id": 5,
        "code": "SIA301",
        "name": "Enterprise Application Integration",
        "description": "Hands-on study of microservices, message brokers, JSON/XML data exchange, and service orchestration."
    },
    {
        "id": 6,
        "code": "CAP401",
        "name": "IT Capstone Project Planning",
        "description": "Covers software requirements specification, system architecture design, and agile team collaboration."
    }
]


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint to verify the API service is running."""
    return jsonify({
        "status": "ok",
        "service": "student-course-api",
        "message": "Service is running"
    }), 200


@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Return all fictional courses as a JSON array."""
    return jsonify(COURSES), 200


@app.route("/api/courses/<course_id>", methods=["GET"])
def get_course_by_id(course_id):
    """Return a single course matching the given integer ID."""
    # Validate that the passed ID is a valid positive integer
    try:
        parsed_id = int(course_id)
    except ValueError:
        return jsonify({
            "error": "Invalid course ID",
            "message": f"'{course_id}' is not a valid integer. Please provide a numeric ID."
        }), 400

    if parsed_id <= 0:
        return jsonify({
            "error": "Invalid course ID",
            "message": "Course ID must be a positive integer."
        }), 400

    # Search the fictional sample data for a matching course
    course = next((c for c in COURSES if c["id"] == parsed_id), None)

    if course is None:
        return jsonify({
            "error": "Course not found",
            "message": f"No course found with id {parsed_id}."
        }), 404

    return jsonify(course), 200


@app.errorhandler(404)
def handle_not_found(_error):
    """Return JSON instead of an HTML page for unknown routes."""
    return jsonify({
        "error": "Not found",
        "message": "The requested endpoint does not exist."
    }), 404


if __name__ == "__main__":
    # Read PORT from environment variables (defaulting to 5000) and bind to 0.0.0.0
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
