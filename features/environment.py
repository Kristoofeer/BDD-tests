from pages.notes_api import NotesApiClient


def before_scenario(context, scenario):
    
    client = NotesApiClient()
    # Получаем все заметки и удаляем каждую по ID
    resp = client.get_all_notes()
    notes = resp.json()
    for note in notes:
        client.delete_note(note['id'])

    context.note_payload = None
    context.created_note_id = None
    context.created_note_payload = None
    context.updated_payload = None
    context.response = None