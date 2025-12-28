from pydantic import BaseModel


class ContextInput(BaseModel):
    host_element: str
    adjacent_element: str
    exposure: str
