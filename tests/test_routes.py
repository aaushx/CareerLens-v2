import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("DATABASE_PATH", os.path.join(tempfile.gettempdir(), "careerlens_test.db"))

from app import create_app


def make_client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_health_ok():
    client = make_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_upload_rejects_non_pdf():
    client = make_client()
    data = {
        "resume": (io.BytesIO(b"not a pdf"), "resume.txt"),
        "job_description": "Python Flask developer with SQL experience needed",
    }
    response = client.post("/upload", data=data, content_type="multipart/form-data")
    assert response.status_code == 400


def test_upload_rejects_short_job_description():
    client = make_client()
    data = {
        "resume": (io.BytesIO(b"%PDF-1.4 fake"), "resume.pdf"),
        "job_description": "short",
    }
    response = client.post("/upload", data=data, content_type="multipart/form-data")
    assert response.status_code == 400
