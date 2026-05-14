class NoteFactory:

    @staticmethod
    def valid_note(title="Default Title", content="Default Content"):
        return {
            "title": title,
            "content": content
        }

    @staticmethod
    def invalid_note():
        # Невалидная заметка: отсутствует title.
        return {
            "content": "Missing title"
        }

    @staticmethod
    def updated_note():
        # Данные для обновления заметки.
        return {
            "title": "Updated Title",
            "content": "Updated Content"
        }