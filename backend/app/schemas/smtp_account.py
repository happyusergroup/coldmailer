from pydantic import BaseModel, ConfigDict


class SMTPCreate(BaseModel):
    name: str
    host: str
    port: int
    username: str
    password: str
    use_ssl: bool = False
    use_tls: bool = True
    daily_limit: int = 100
    hourly_limit: int = 20


class SMTPResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    host: str
    port: int
    username: str
    use_ssl: bool
    use_tls: bool
    is_active: bool
    daily_limit: int
    hourly_limit: int
