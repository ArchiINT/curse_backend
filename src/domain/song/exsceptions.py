class SongNotFoundError(Exception):
    def __init__(self, entity_id: int):
        super().__init__(f"Song with id {entity_id} not found")
        self.entity_id = entity_id