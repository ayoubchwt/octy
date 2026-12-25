from ninja import NinjaAPI, ModelSchema 
from .models import Job

class JobBaseOut(ModelSchema) : 
    id : str 
    class Meta: 
        model = Job
        exclude = ["source_job_id"]
    @staticmethod
    def resolve_id(obj) : 
        return str(obj.id)
        

class JobListOut(JobBaseOut) :
    class Meta(JobBaseOut.Meta): 
        exclude= ["description","source_job_id"]
    
class JobDetailsOut(JobBaseOut) : 
    pass