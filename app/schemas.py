from typing import Annotated, Optional, List
from annotated_types import Ge, Le
from pydantic import BaseModel, EmailStr, ConfigDict, StringConstraints
from datetime import datetime
# ---------- Reusable type aliases ----------

NameStr = Annotated[str, StringConstraints(min_length=1, max_length=100)]

class RetrieveTimeEntry(BaseModel):
    id: int
    name: NameStr
    startTime: datetime
    endTime: Optional[datetime] = None
    duration: Optional[int] = None

    model_config = {
        "from_attributes": True
    }

class StartTimeEntry(BaseModel):
    name: NameStr

class EndTimeEntry(BaseModel):
    id: int
