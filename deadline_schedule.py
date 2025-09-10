# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

from typing import List, Tuple, Optional

Job = Tuple[str, int, int]   # (job_id, profit, deadline)

def schedule_jobs(jobs: List[Job]) -> Tuple[int, List[Optional[str]]]:

    if not jobs:
        return 0, []

    # sort by profit (desc)
    jobs_sorted = sorted(jobs, key=lambda x: x[1], reverse=True)

    max_deadline = max(d for _, _, d in jobs_sorted)
    timeline: List[Optional[str]] = [None] * max_deadline  # slots 1..max_deadline

    total_profit = 0
    for job_id, profit, deadline in jobs_sorted:
        # find latest free slot ≤ deadline
        t = min(deadline, max_deadline)
        while t > 0 and timeline[t-1] is not None:
            t -= 1
        if t > 0:  # found a free slot
            timeline[t-1] = job_id
            total_profit += profit

    return total_profit, timeline


# -------- Example usage --------
if __name__ == "__main__":
    # (job_id, profit, deadline)
    jobs = [
        ("A", 100, 2),
        ("B", 10, 1),
        ("C", 15, 2),
        ("D", 27, 1),

    ]

    total, plan = schedule_jobs(jobs)
    print("Total profit:", total)
    print("Timeline (t=1..D):", plan)
    # Example output:
    # Total profit: 142
    # Timeline (t=1..D): ['C', 'A', 'E']