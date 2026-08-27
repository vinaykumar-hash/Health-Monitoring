import uuid
from datetime import datetime

class ShortTermMemory:
    def __init__(self):
        self.session_data = {}

    def update(self, patient_id, data):
        if patient_id not in self.session_data:
            self.session_data[patient_id] = []
        self.session_data[patient_id].append({"timestamp": datetime.utcnow(), "data": data})

class LongTermMemory:
    def __init__(self, db_session):
        self.db = db_session

    def get_history(self, patient_id):
        # Fetch from PostgreSQL
        return []
