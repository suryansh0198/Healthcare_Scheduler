
import threading, time, queue
from utils import log, update_status
from banker import is_safe_state

class Process:
    def __init__(self, pid, name, arrival, burst, priority):
        self.pid=pid
        self.name=name
        self.arrival=arrival
        self.burst=burst
        self.remaining=burst
        self.priority=priority
        self.start_time=None
        self.finish_time=None

    def __repr__(self):
        return f"P{self.pid}({self.name},pri={self.priority},arr={self.arrival},burst={self.burst})"

def fcfs(processes, tick_callback=None):
    timeline=[]
    processes=sorted(processes, key=lambda p:(p.arrival, p.pid))
    time_now=0
    for p in processes:
        if time_now < p.arrival:
            time_now = p.arrival
        p.start_time = time_now
        update_status(p.pid, 'running')
        log(f"Running {p}")
        # simulate
        while p.remaining>0:
            time.sleep(0.1)
            p.remaining -= 1
            time_now += 1
            if tick_callback:
                tick_callback(p.pid, time_now)
        p.finish_time=time_now
        update_status(p.pid, 'terminated')
        timeline.append((p.pid, p.start_time, p.finish_time))
    return timeline

def sjf(processes, tick_callback=None):
    time_now=0
    timeline=[]
    ready=[]
    processes=sorted(processes, key=lambda p:(p.arrival, p.pid))
    i=0
    while i < len(processes) or ready:
        while i < len(processes) and processes[i].arrival <= time_now:
            ready.append(processes[i]); i+=1
        if not ready:
            time_now = processes[i].arrival
            continue
        # pick shortest remaining burst
        ready.sort(key=lambda x: (x.remaining, x.arrival))
        p = ready.pop(0)
        p.start_time = time_now if p.start_time is None else p.start_time
        update_status(p.pid, 'running')
        log(f"Running {p}")
        while p.remaining>0:
            time.sleep(0.1)
            p.remaining -= 1
            time_now += 1
            if tick_callback:
                tick_callback(p.pid, time_now)
        p.finish_time=time_now
        update_status(p.pid, 'terminated')
        timeline.append((p.pid, p.start_time, p.finish_time))
    return timeline

def priority_scheduling(processes, preemptive=False, tick_callback=None):
    time_now=0
    timeline=[]
    ready=[]
    processes=sorted(processes, key=lambda p:(p.arrival,p.pid))
    i=0
    while i < len(processes) or ready:
        while i<len(processes) and processes[i].arrival <= time_now:
            ready.append(processes[i]); i+=1
        if not ready:
            time_now = processes[i].arrival
            continue
        # lower priority number = higher priority
        ready.sort(key=lambda x: (x.priority, x.arrival))
        p = ready[0]
        if preemptive:
            # run 1 unit, then re-evaluate
            if p.start_time is None: p.start_time=time_now
            update_status(p.pid,'running')
            time.sleep(0.1); p.remaining-=1; time_now+=1
            if tick_callback: tick_callback(p.pid, time_now)
            if p.remaining==0:
                p.finish_time=time_now; update_status(p.pid,'terminated'); timeline.append((p.pid,p.start_time,p.finish_time)); ready.pop(0)
        else:
            ready.pop(0)
            if p.start_time is None: p.start_time=time_now
            update_status(p.pid,'running')
            while p.remaining>0:
                time.sleep(0.1); p.remaining-=1; time_now+=1
                if tick_callback: tick_callback(p.pid, time_now)
            p.finish_time=time_now; update_status(p.pid,'terminated'); timeline.append((p.pid,p.start_time,p.finish_time))
    return timeline

def round_robin(processes, quantum=2, tick_callback=None):
    time_now=0
    timeline=[]
    q=[]
    processes=sorted(processes, key=lambda p:(p.arrival,p.pid))
    i=0
    while i < len(processes) or q:
        while i<len(processes) and processes[i].arrival <= time_now:
            q.append(processes[i]); i+=1
        if not q:
            time_now = processes[i].arrival
            continue
        p = q.pop(0)
        if p.start_time is None: p.start_time=time_now
        update_status(p.pid,'running')
        run = min(quantum, p.remaining)
        for _ in range(run):
            time.sleep(0.1); p.remaining-=1; time_now+=1
            if tick_callback: tick_callback(p.pid,time_now)
        if p.remaining>0:
            q.append(p)
        else:
            p.finish_time=time_now; update_status(p.pid,'terminated'); timeline.append((p.pid,p.start_time,p.finish_time))
    return timeline

def multilevel_queue(processes, tick_callback=None):
    # Simple MLQ: queue0 for priority 0-1 (RR q=2), queue1 for priority 2-3 (FCFS)
    q0=[p for p in processes if p.priority<=1]
    q1=[p for p in processes if p.priority>1]
    timeline=[]
    # run q0 with RR
    timeline += round_robin(q0, quantum=2, tick_callback=tick_callback)
    # then q1 with FCFS
    timeline += fcfs(q1, tick_callback=tick_callback)
    return timeline
