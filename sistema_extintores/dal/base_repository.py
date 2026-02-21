from .database import Database

class BaseRepository:
    def __init__(self, db: Database):
        self.db = db

    def get_all(self):
        raise NotImplementedError

    def get_by_id(self, id):
        raise NotImplementedError

    def add(self, entity):
        raise NotImplementedError

    def update(self, entity):
        raise NotImplementedError

    def delete(self, id):
        raise NotImplementedError