import numpy as np

class Student:
    def __init__(self, id, initial_ipk=3.0, initial_stress=30, initial_energy=80):
        self.id = id
        self.ipk = initial_ipk
        self.stress = initial_stress
        self.energy = initial_energy
        
        # Traits (0-100 scale, higher means more of that trait)
        self.discipline = np.random.randint(40, 80) # Kecenderungan belajar
        self.social = np.random.randint(40, 80)     # Kecenderungan nongkrong/organisasi
        self.ambis = np.random.randint(30, 70)      # Kecenderungan ikut kompetisi/panitia
        self.grit = np.random.randint(50, 90)       # Ketahanan terhadap stress
        
        self.history = [] # To store daily/weekly stats

    def update_daily(self):
        # Basic daily changes (e.g., energy decay, stress decay if not active)
        self.energy = max(0, self.energy - 5) # Passive energy drain
        self.stress = max(0, self.stress - 2) # Passive stress reduction
        
        # Store current state
        self.history.append({
            'day': len(self.history) + 1,
            'ipk': self.ipk,
            'stress': self.stress,
            'energy': self.energy
        })

    def take_action(self, action_type):
        # This is where Izzy's interactive choices will call this method
        if action_type == "belajar":
            self.ipk += 0.05 * (self.discipline / 100)
            self.stress += 5
            self.energy -= 10
        elif action_type == "nongkrong":
            self.stress = max(0, self.stress - 10)
            self.energy -= 15
            self.ipk -= 0.02 # Small IPK hit for distraction
        # Add more actions for panitia, organisasi, kompetisi, etc.
        
        self.ipk = np.clip(self.ipk, 0.0, 4.0)
        self.stress = np.clip(self.stress, 0, 100)
        self.energy = np.clip(self.energy, 0, 100)

    def handle_event(self, event_type):
        # Stochastic events impacting the student
        if event_type == "kuis_dadakan":
            self.stress += 15
            if self.discipline < 50: # Harder for less disciplined students
                self.ipk -= 0.1
            else:
                self.ipk += 0.05 # Small boost for prepared students
        # Add more event handlers
        # Tambahkan di dalam metode handle_event(self, event_type) di student.py
        # ... (kode sebelumnya)
        elif event_type == "tugas_deadline":
            self.stress += 10
            self.energy -= 10
            performance = 0.4*discipline + 0.3*energy - 0.3*stress
            if self.discipline < 60: # Lebih sulit bagi yang kurang disiplin
                self.ipk -= 0.05
        elif event_type == "nongkrong_ajakan":
            if np.random.rand() < (self.social / 100): # Probabilitas berdasarkan trait sosial
                self.stress = max(0, self.stress - 15) # Mengurangi stress
                self.energy -= 20
                self.ipk -= 0.03 # Sedikit penurunan IPK karena waktu terpakai
                print(f"Mahasiswa {self.id} nongkrong!")
        elif event_type == "rapat_organisasi":
            if np.random.rand() < (self.ambis / 100): # Probabilitas berdasarkan trait ambis
                self.stress += 5
                self.energy -= 15
                # Potensi peningkatan 'ambis' atau 'social' di masa depan
                print(f"Mahasiswa {self.id} ikut rapat organisasi.")
        elif event_type == "sakit":
            self.stress += 20
            self.energy = 0
            self.ipk -= 0.1 # Penurunan IPK signifikan
        # ... tambahkan event lain seperti 'kompetisi', 'panitia', 'motivasi_melonjak'

    def check_burnout(self):
        return self.stress > 90

    def __repr__(self):
        return f"Student(ID={self.id}, IPK={self.ipk:.2f}, Stress={self.stress:.0f}, Energy={self.energy:.0f})"
    
