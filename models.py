from sqlalchemy import Column, Integer, String, Text
from database import Base
import json

class RequestData(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    endpoint = Column(String(255))
    data = Column(Text)  # armazenamos o JSON como texto

    def set_data(self, data_dict):
        """Converte o dicionário recebido para texto JSON antes de salvar."""
        self.data = json.dumps(data_dict, ensure_ascii=False)

    def get_data(self):
        """Retorna o JSON armazenado como dicionário Python."""
        try:
            return json.loads(self.data)
        except Exception:
            return None
