from behave import given, when, then
from pages.notes_api import NotesApiClient
from factories.note_factory import NoteFactory

client = NotesApiClient()


#GIVEN

@given('I have a valid note payload')
def step_given_valid_note_payload(context):
    context.note_payload = NoteFactory.valid_note()


@given('I have an invalid note payload')
def step_given_invalid_note_payload(context):
    context.note_payload = NoteFactory.invalid_note()


@given('the database is empty')
def step_given_database_empty(context):
    # Получаем все заметки и удаляем каждую
    resp = client.get_all_notes()
    notes = resp.json()
    for note in notes:
        client.delete_note(note['id'])


@given('I have created a note')
def step_given_created_note(context):
    payload = NoteFactory.valid_note()
    resp = client.create_note(payload)
    assert resp.status_code == 200, f"Failed to create note: {resp.status_code}"
    data = resp.json()
    context.created_note_id = data['id']
    context.created_note_payload = payload


@given('I have created a note with title "{title}" and content "{content}"')
def step_given_created_specific_note(context, title, content):
    payload = NoteFactory.valid_note(title=title, content=content)
    resp = client.create_note(payload)
    assert resp.status_code == 200


#WHEN

@when('I send a POST request to "{endpoint}"')
def step_when_post(context, endpoint):
    context.response = client.create_note(context.note_payload)


@when('I send a GET request to "{endpoint}"')
def step_when_get(context, endpoint):
    if '{id}' in endpoint:
        note_id = context.created_note_id
        context.response = client.get_note_by_id(note_id)
    elif endpoint == "/notes":
        context.response = client.get_all_notes()
    else:
        # Невалидный ID: /notes/999
        note_id = int(endpoint.split('/')[-1])
        context.response = client.get_note_by_id(note_id)


@when('I send a PUT request to "{endpoint}" with updated data')
def step_when_put(context, endpoint):
    context.updated_payload = NoteFactory.updated_note()
    if '{id}' in endpoint:
        note_id = context.created_note_id
        context.response = client.update_note(note_id, context.updated_payload)
    else:
        note_id = int(endpoint.split('/')[-1])
        context.response = client.update_note(note_id, context.updated_payload)


@when('I send a DELETE request to "{endpoint}"')
def step_when_delete(context, endpoint):
    if '{id}' in endpoint:
        note_id = context.created_note_id
        context.response = client.delete_note(note_id)
    else:
        note_id = int(endpoint.split('/')[-1])
        context.response = client.delete_note(note_id)


#THEN

@then('the response status code should be {status_code:d}')
def step_then_status_code(context, status_code):
    actual = context.response.status_code
    assert actual == status_code, f"Expected {status_code}, got {actual}"


@then('the response should contain the correct title')
def step_then_correct_title(context):
    data = context.response.json()
    assert data['title'] == context.note_payload['title']


@then('the response should be an empty list')
def step_then_empty_list(context):
    assert context.response.json() == []


@then('the response should contain at least one note')
def step_then_contains_notes(context):
    assert len(context.response.json()) > 0


@then('the response title should be the title of the created note')
def step_then_title_matches_created(context):
    data = context.response.json()
    assert data['title'] == context.created_note_payload['title']


@then('the response should contain the updated title')
def step_then_updated_title(context):
    data = context.response.json()
    assert data['title'] == context.updated_payload['title']


@then('the response should contain "{field}"')
def step_then_contains_field(context, field):
    data = context.response.json()
    assert field in data, f"Field '{field}' not found in response"