from ninja import Router, Status
from ninja.pagination import paginate
from .schemas import JobListOut
from .selectors import JobSelector

router = Router(tags=["jobs"])
@router.get("/",response=list[JobListOut])
@paginate
def list_jobs(request , search : str | None = None, source : str | None = None, country : str | None = None ) :
    return  JobSelector.job_list_get(search=search, source=source, country=country)    
