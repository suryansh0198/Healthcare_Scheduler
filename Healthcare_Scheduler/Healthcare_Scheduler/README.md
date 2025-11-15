
# Healthcare Process Scheduling System (Simulation)
**Project:** Healthcare Process Scheduling System for Critical Patient Management  
**Team:** Team Pulse OS

## परिचय
यह प्रोजेक्ट Operating System के scheduling algorithms (FCFS, SJF, Priority, Round Robin, Multi-Level Queue) को अस्पताल परिदृश्यों में लागू करके patient/tasks का scheduling simulate करता है। इसमें resource allocation के लिए Banker's Algorithm, synchronization (Locks), और emergency interrupt handling शामिल हैं।

## आवश्यकताएँ
- Python 3.8+
- कोई external library नहीं (स्टैंडर्ड लाइब्रेरी: tkinter, sqlite3, threading, queue, time)

## फाइलें
- `main.py` : GUI और simulation orchestration
- `scheduler.py` : Scheduling algorithms (FCFS, SJF, Priority, RR, MLQ) और प्रक्रिया मॉडल
- `banker.py` : Banker's Algorithm (resource allocation / deadlock safety)
- `db_init.py` : SQLite DB initialization और sample data insert
- `utils.py` : सहायक functions
- `sample_data.json` : कुछ sample patients
- `run.sh` : Linux / macOS पर run करने के लिये शॉर्टकट (optional)

## रन करने का तरीका (Windows / Linux / macOS)
1. सुनिश्चित करें कि Python 3 इंस्टॉल है।
2. टर्मिनल/कमांड प्रॉम्प्ट खोलें और project folder में जाएँ:
   ```bash
   cd /mnt/data/Healthcare_Scheduler
   ```
3. डेटाबेस बनाएं और sample data डालें:
   ```bash
   python3 db_init.py
   ```
4. एप्लिकेशन चलाएँ:
   ```bash
   python3 main.py
   ```

GUI में आप नए patient add कर सकते हैं, बिग-इमरजेंसी को simulate कर सकते हैं, और अलग-अलग scheduling algorithm चुनकर simulation चला सकते हैं।

