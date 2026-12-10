from ninja import Router, Status
from ninja.pagination import paginate
from .schemas import JobListOut
router = Router(tags=["jobs"])
@router.get("/",response=list[JobListOut])
@paginate
def list_jobs(request , search = )
