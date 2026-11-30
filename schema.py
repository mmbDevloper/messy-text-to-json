from pydantic import BaseModel, Field

#create a Pydantic model to represent the structured information extracted from a job posting.
class Extracted(BaseModel):
    #Structured information extracted from a job posting.
    #if below fields of the job is missing, it will be set to none or empty list as appropriate.
    job_title: str | None = None 
    company_name: str | None = None
    location: str | None = None
    job_type: str | None = None
    salary: str | None = None
    experience: str | None = None
    required_skills: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)
    qualifications: list[str] = Field(default_factory=list)
    application_email: str | None = None
    application_url: str | None = None
