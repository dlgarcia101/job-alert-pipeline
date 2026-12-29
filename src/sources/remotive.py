
# this is my repo for Muse Project

import httpx

URL =  "https://remotive.com/api/remote-jobs"


#function for fetching jobs:
def fetch_jobs(limit = 10):
    response  = httpx.get(
        URL,
        params={"search":"python","limit":limit},
        timeout=15,
    )
    response.raise_for_status()
    jobs = response.json()['jobs']
    return[
        {
            "title": job['title'],
            "company": job['company_name'],
            'location': job['candidate_required_location'],
            'url':job['url'],
            'posted_date': job['publication_date'],
            'source': 'removtive'
         }
         for job in jobs
    ]
