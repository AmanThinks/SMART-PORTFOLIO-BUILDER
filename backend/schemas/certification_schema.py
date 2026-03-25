from pydantic import BaseModel

class CertificationResponse(BaseModel):
    id: int
    certification_name: str
    issuer: str
    year: str
    certificate_file_path: str

    model_config = {
        "from_attributes": True
    }