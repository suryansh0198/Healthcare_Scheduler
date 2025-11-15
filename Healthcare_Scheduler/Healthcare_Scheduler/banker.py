
# Simplified Banker's Algorithm for resource safety check.
# Resources and requests are dictionaries of resource_name -> count
def is_safe_state(total, allocated, request):
    # total: dict name->total count
    # allocated: dict pid -> {res:count}
    # request: dict pid -> {res:count} for outstanding requests
    # compute available
    available = {r: total[r] - sum(allocated.get(p, {}).get(r,0) for p in allocated) for r in total}
    # Work-copy and Finish
    work = dict(available)
    finish = {p: False for p in allocated}
    # Temporary need = request
    need = {p: request.get(p, {}) for p in allocated}
    changed = True
    while changed:
        changed=False
        for p in allocated:
            if not finish[p]:
                # check if need <= work
                ok = all( need.get(p, {}).get(r,0) <= work.get(r,0) for r in total )
                if ok:
                    # assume p finishes: release allocated resources
                    for r in total:
                        work[r] = work.get(r,0) + allocated.get(p, {}).get(r,0)
                    finish[p]=True
                    changed=True
    # safe if all finished
    return all(finish.values())
