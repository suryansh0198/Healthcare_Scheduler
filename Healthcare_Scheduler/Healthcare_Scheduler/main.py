import tkinter as tk
from tkinter import ttk, messagebox
import threading, sqlite3, time
from utils import fetch_patients
from scheduler import Process, fcfs, sjf, priority_scheduling, round_robin, multilevel_queue
DB='healthcare.db'

class App:
    def __init__(self, root):
        self.root=root
        root.title('🏥 Healthcare Process Scheduling Simulator')
        root.geometry('1200x750')
        root.configure(bg='#2e2e2e')

        self.setup_styles()
        self.create_widgets()
        try:
            self.refresh_patients()
        except:
            self.log('⚠️ Database not initialized. Click "Initialize DB"')

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        # Dark theme configurations
        style.configure('TLabel', background='#2e2e2e', foreground='#ffffff')
        style.configure('Title.TLabel', font=('Segoe UI', 16, 'bold'), foreground='#ffffff')
        style.configure('TButton', font=('Segoe UI', 10), relief='raised', borderwidth=2)
        style.map('TButton', background=[('active', '#555555')], foreground=[('active', '#ffffff')])
        style.configure('Treeview', background='#1e1e1e', foreground='#ffffff', fieldbackground='#1e1e1e', rowheight=25, font=('Segoe UI', 9))
        style.configure('Treeview.Heading', background='#333333', foreground='#ffffff', font=('Segoe UI', 10, 'bold'))
        style.map('Treeview', background=[('selected', '#555555')])

    def create_widgets(self):
        # Top header
        header = tk.Frame(self.root, bg='#000000', height=60, relief='raised', borderwidth=2)
        header.pack(fill='x', padx=0, pady=0)
        tk.Label(header, text='🏥 Healthcare Scheduler - CPU Scheduling Algorithms',
                font=('Segoe UI', 18, 'bold'), bg='#000000', fg='white').pack(pady=10)

        # Main container
        main_container = tk.Frame(self.root, bg='#2e2e2e')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)

        # Left panel
        frm_left = tk.LabelFrame(main_container, text='⚙️ Control Panel', font=('Segoe UI', 12, 'bold'),
                                bg='#1e1e1e', fg='#ffffff', padx=15, pady=15, relief='sunken', borderwidth=2)
        frm_left.pack(side='left', fill='y', padx=(0,10))

        # Patient Input Section
        tk.Label(frm_left, text='➕ Add Patient/Task', font=('Segoe UI', 11, 'bold'),
                bg='#1e1e1e', fg='#ffffff').pack(pady=(0,10))

        tk.Label(frm_left, text='Name:', bg='#1e1e1e', fg='#ffffff').pack(anchor='w')
        self.name_var=tk.StringVar(value='Patient')
        tk.Entry(frm_left, textvariable=self.name_var, width=20, bg='#333333', fg='#ffffff', insertbackground='#ffffff').pack(pady=3)

        tk.Label(frm_left, text='Arrival Time (ms):', bg='#1e1e1e', fg='#ffffff').pack(anchor='w', pady=(10,0))
        self.arrival_var=tk.IntVar(value=0)
        tk.Entry(frm_left, textvariable=self.arrival_var, width=20, bg='#333333', fg='#ffffff', insertbackground='#ffffff').pack(pady=3)

        tk.Label(frm_left, text='Burst Time (ms):', bg='#1e1e1e', fg='#ffffff').pack(anchor='w', pady=(10,0))
        self.burst_var=tk.IntVar(value=5)
        tk.Entry(frm_left, textvariable=self.burst_var, width=20, bg='#333333', fg='#ffffff', insertbackground='#ffffff').pack(pady=3)

        tk.Label(frm_left, text='Priority (0=Highest):', bg='#1e1e1e', fg='#ffffff').pack(anchor='w', pady=(10,0))
        self.prio_var=tk.IntVar(value=2)
        tk.Entry(frm_left, textvariable=self.prio_var, width=20, bg='#333333', fg='#ffffff', insertbackground='#ffffff').pack(pady=3)

        tk.Button(frm_left, text='➕ Add Patient', command=self.add_patient,
                 bg='#28a745', fg='white', font=('Segoe UI', 10, 'bold'), width=18, relief='raised', borderwidth=2).pack(pady=10)

        # Database section
        tk.Frame(frm_left, bg='#1e1e1e', height=2).pack(fill='x', pady=10)
        tk.Button(frm_left, text='🔧 Initialize DB (Sample)', command=self.init_db,
                 bg='#ffc107', fg='black', font=('Segoe UI', 10, 'bold'), width=18, relief='raised', borderwidth=2).pack(pady=5)

        # Algorithm selection
        tk.Label(frm_left, text='📋 Select Algorithm', font=('Segoe UI', 11, 'bold'),
                bg='#1e1e1e', fg='#ffffff').pack(pady=20)
        self.algo = tk.StringVar(value='FCFS')
        algorithms = ['FCFS','SJF','Priority (Non-preemptive)','Priority (Preemptive)','Round Robin','Multi-Level Queue']
        for a in algorithms:
            tk.Radiobutton(frm_left, text=a, variable=self.algo, value=a, bg='#1e1e1e', fg='#ffffff',
                          selectcolor='#555555', font=('Segoe UI', 9)).pack(anchor='w', pady=2)

        # Quantum
        tk.Label(frm_left, text='⏱️ RR Quantum (ms):', bg='#1e1e1e', fg='#ffffff').pack(anchor='w', pady=15)
        self.quantum=tk.IntVar(value=2)
        tk.Entry(frm_left, textvariable=self.quantum, width=20, bg='#333333', fg='#ffffff', insertbackground='#ffffff').pack(pady=3)

        # Run buttons
        tk.Button(frm_left, text='▶️ Run Simulation', command=self.run_sim,
                 bg='#007bff', fg='white', font=('Segoe UI', 11, 'bold'), width=18, relief='raised', borderwidth=2).pack(pady=10)
        tk.Button(frm_left, text='🚨 Emergency (Interrupt)', command=self.sim_emergency,
                 bg='#dc3545', fg='white', font=('Segoe UI', 10, 'bold'), width=18, relief='raised', borderwidth=2).pack(pady=5)

        # Right panel
        frm_right = tk.Frame(main_container, bg='#1e1e1e', relief='sunken', borderwidth=2)
        frm_right.pack(side='right', fill='both', expand=True)

        # Logs section
        tk.Label(frm_right, text='📝 Execution Logs', font=('Segoe UI', 11, 'bold'),
                bg='#1e1e1e', fg='#ffffff').pack(anchor='w', padx=10, pady=(10,5))
        self.logbox=tk.Text(frm_right, height=10, bg='#333333', fg='#ffffff', font=('Courier New', 9), insertbackground='#ffffff')
        self.logbox.pack(fill='x', padx=10, pady=5)

        # Patient table section
        tk.Label(frm_right, text='👥 Patient Queue', font=('Segoe UI', 11, 'bold'),
                bg='#1e1e1e', fg='#ffffff').pack(anchor='w', padx=10, pady=(10,5))
        cols=('id','name','arrival','burst','priority','status')
        tree_frame = tk.Frame(frm_right, bg='#1e1e1e')
        tree_frame.pack(fill='both', expand=True, padx=10, pady=5)
        self.tree = ttk.Treeview(tree_frame, columns=cols, show='headings', height=8)
        for c in cols:
            self.tree.heading(c, text=c.upper())
            self.tree.column(c, width=80)
        # Add scrollbars
        v_scroll = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        h_scroll = ttk.Scrollbar(tree_frame, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        self.tree.pack(side='left', fill='both', expand=True)
        v_scroll.pack(side='right', fill='y')
        h_scroll.pack(side='bottom', fill='x')

        # Gantt timeline section
        tk.Label(frm_right, text='📊 Gantt Chart Timeline', font=('Segoe UI', 11, 'bold'),
                bg='#1e1e1e', fg='#ffffff').pack(anchor='w', padx=10, pady=(10,5))
        self.timeline = tk.Text(frm_right, height=8, bg='#333333', fg='#ffffff', font=('Courier New', 9), insertbackground='#ffffff')
        self.timeline.pack(fill='both', expand=True, padx=10, pady=(5,10))

    def init_db(self):
        try:
            import db_init
            db_init.init_db()
            messagebox.showinfo('✅ Success','Database initialized with sample data')
            self.refresh_patients()
        except Exception as e:
            messagebox.showerror('❌ Error', f'DB init failed: {e}')

    def add_patient(self):
        try:
            name=self.name_var.get()
            a=self.arrival_var.get(); b=self.burst_var.get(); p=self.prio_var.get()
            conn=sqlite3.connect(DB); c=conn.cursor()
            c.execute('INSERT INTO patients (name,arrival,burst,priority,status) VALUES (?,?,?,?,?)', (name,a,b,p,'new'))
            conn.commit(); conn.close()
            self.refresh_patients()
            self.log(f'✅ Added: {name} (Arrival: {a}ms, Burst: {b}ms, Priority: {p})')
        except Exception as e:
            self.log(f'❌ Error adding patient: {e}')

    def refresh_patients(self):
        for i in self.tree.get_children(): 
            self.tree.delete(i)
        try:
            rows = fetch_patients()
            for r in rows:
                self.tree.insert('', 'end', values=r)
            self.log('🔄 Refreshed patient list.')
        except Exception as e:
            self.log(f'⚠️ Error refreshing: {e}')

    def log(self,msg):
        self.logbox.insert('end', f"[{time.strftime('%H:%M:%S')}] {msg}\n")
        self.logbox.see('end')
        self.root.update()

    def run_sim(self):
        try:
            rows = fetch_patients()
            if not rows:
                messagebox.showwarning('⚠️ Warning','No patients in queue!')
                return
            procs = [Process(pid=r[0], name=r[1], arrival=r[2], burst=r[3], priority=r[4]) for r in rows]
            algo = self.algo.get()
            
            if algo == 'FCFS':
                procs.sort(key=lambda p: p.arrival)
            elif algo == 'SJF':
                procs.sort(key=lambda p: p.burst)
            elif 'Priority' in algo:
                procs.sort(key=lambda p: p.priority)
            
            self.log(f"▶️ Starting simulation: {algo}")
            self.timeline.delete('1.0','end')
            t = threading.Thread(target=self._run_thread, args=(procs,algo,self.quantum.get()), daemon=True)
            t.start()
        except Exception as e:
            self.log(f'❌ Error: {e}')

    def _run_thread(self, procs, algo, quantum):
        try:
            if algo=='FCFS':
                timeline = fcfs(procs)
            elif algo=='SJF':
                timeline = sjf(procs)
            elif algo=='Priority (Preemptive)':
                timeline = priority_scheduling(procs, preemptive=True)
            elif algo=='Priority (Non-preemptive)':
                timeline = priority_scheduling(procs, preemptive=False)
            elif algo=='Round Robin':
                timeline = round_robin(procs, quantum=quantum)
            else:
                timeline = multilevel_queue(procs)
            
            s = '\n'.join([f'PID {t[0]}: ▶️ {t[1]}ms → ⏹️ {t[2]}ms' for t in timeline])
            self.root.after(0, lambda: self.timeline.insert('end', s))
            self.root.after(0, self.refresh_patients)
            self.log('✅ Simulation completed!')
        except Exception as e:
            self.log(f'❌ Simulation Error: {e}')

    def sim_emergency(self):
        try:
            conn=sqlite3.connect(DB); c=conn.cursor()
            c.execute("INSERT INTO patients (name,arrival,burst,priority,status) VALUES (?,?,?,?,?)", ('🚨 EMERGENCY',0,1,0,'new'))
            conn.commit(); conn.close()
            self.refresh_patients()
            self.log('🚨 Emergency patient added (High Priority)!')
        except Exception as e:
            self.log(f'❌ Error: {e}')

if __name__=='__main__':
    root=tk.Tk(); app=App(root); root.mainloop()
