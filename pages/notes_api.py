import requests

BASE_URL = "http://127.0.0.1:8000"


class NotesApiClient:

    @staticmethod
    def create_note(payload):
        return requests.post(f"{BASE_URL}/notes", json=payload)

    @staticmethod
    def get_all_notes():
        return requests.get(f"{BASE_URL}/notes")

    @staticmethod
    def get_note_by_id(note_id):
        return requests.get(f"{BASE_URL}/notes/{note_id}")

    @staticmethod
    def update_note(note_id, payload):
        return requests.put(f"{BASE_URL}/notes/{note_id}", json=payload)

    @staticmethod
    def delete_note(note_id):
        return requests.delete(f"{BASE_URL}/notes/{note_id}")