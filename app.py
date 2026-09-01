"""Application entry point for the CampusAI web experience."""
from backend.app import app


if __name__ == "__main__":
    app.run(debug=True, port=5000)
