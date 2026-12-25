from .models import Job
from django.db.models import Q
class JobSelector:
    @staticmethod
    def job_list_get(
    *, 
    search : str | None = None,
    source : str | None = None,        
    country : str | None = None
    ): 
        jobs = Job.objects.all()
        if search :
            jobs.filter(
                Q(title__contains=search) | 
                Q(company__contains=search) | 
                Q(skills__contains=search)
            ) 
        if source : 
            jobs.filter(
                source__exact=source
            )
        if country : 
            jobs.filter(
                country__exact=country
            )
        return jobs
