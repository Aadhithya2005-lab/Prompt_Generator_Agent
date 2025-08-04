from pydantic import BaseModel

class InstructionSchema(BaseModel):
    target: str
    purpose: str
    context: str
    constraints: str
    instruction: str
