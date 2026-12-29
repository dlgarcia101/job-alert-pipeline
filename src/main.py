

# main py program

from src.sources.remotive import fetch_jobs

def main():
    for job in fetch_jobs(limit=10):
        print(f"{job['title']} - {job['company']} - {job['location']}")


if __name__ == '__main__':
    main()