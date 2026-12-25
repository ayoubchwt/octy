export interface Job {
    title : string;
    company : string;
    location : string; 
    country: string;
    employment_type : string;
    language : string;
    description : string; 
    url : string;
    salary_min : number;
    salary_max : number;
    salary_currency : string;
    salary_period : string;
    skills : string[]; 
    source : string; 
    source_job_id : string; 
    posted_at : string; 
    first_seen_at : string;
}