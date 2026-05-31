import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from student import Student # Import kelas Student yang sudah Anda buat

# --- Simulation Parameters (dapat disesuaikan oleh Izzy via st.sidebar) ---
NUM_STUDENTS = 100
NUM_WEEKS = 16 # Satu semester

# --- Inisialisasi Mahasiswa ---
students = [Student(i) for i in range(NUM_STUDENTS)]

# Tambahkan di app.py, di luar kelas Student dan loop simulasi
def evolve_strategies(students):
    st.write("Mengevaluasi strategi mahasiswa...")
    struggling_students = [s for s in students if s.ipk < 2.0 or s.check_burnout()]
    successful_students = [s for s in students if s.ipk >= 3.5 and s.stress < 50 and s.energy > 30]

    if len(successful_students) > 0:
        for i, student in enumerate(struggling_students):
            if len(successful_students) == 0: # Handle case where no successful students exist
                break
            mentor = np.random.choice(successful_students)
            new_student = Student(student.id, initial_ipk=3.0, initial_stress=30, initial_energy=80)
            
            # Inherit traits with slight variation
            new_student.discipline = np.clip(mentor.discipline + np.random.randint(-10, 10), 0, 100)
            new_student.social = np.clip(mentor.social + np.random.randint(-10, 10), 0, 100)
            new_student.ambis = np.clip(mentor.ambis + np.random.randint(-10, 10), 0, 100)
            new_student.grit = np.clip(mentor.grit + np.random.randint(-10, 10), 0, 100)
            
            students[students.index(student)] = new_student # Replace in the main list
        st.write(f"{len(struggling_students)} mahasiswa diganti dengan strategi baru.")
    else:
        st.write("Tidak ada strategi sukses untuk direplikasi saat ini.")
    return students

# Contoh fungsi untuk mengumpulkan data agregat setelah simulasi
def get_aggregate_data(students):
    final_ipks = [s.ipk for s in students]
    final_stresses = [s.stress for s in students]
    final_energies = [s.energy for s in students]
    return pd.DataFrame({
        'IPK': final_ipks,
        'Stress': final_stresses,
        'Energy': final_energies
    })

# Panggil setelah loop simulasi selesai
# aggregate_df = get_aggregate_data(students)
# st.write(aggregate_df.describe())

# --- Streamlit UI ---
st.title("Evolusi Strategi Mahasiswa dalam Bertahan Hidup")
st.markdown("Simulasi Agent-Based Modeling tentang strategi mahasiswa di perkuliahan.")

st.sidebar.header("Kontrol Simulasi")
selected_student_id = st.sidebar.slider("Pilih Mahasiswa untuk Detail", 0, NUM_STUDENTS - 1, 0)
selected_student = students[selected_student_id]

# --- Tombol Mulai Simulasi ---
if st.sidebar.button("Mulai Simulasi"): 
    # Loop utama simulasi
    for week in range(NUM_WEEKS):
        st.subheader(f"Minggu {week + 1}")
        for student in students:
            student.update_daily() # Panggil metode update_daily dari kelas Student
            
            # --- Implementasi Event Stokastik di sini ---
            # Contoh: Kuis Dadakan
            if np.random.rand() < 0.1: # 10% kemungkinan setiap minggu
                student.handle_event("kuis_dadakan")
            
            # --- Pilihan Mahasiswa (akan diintegrasikan dengan UI Izzy) ---
            if student.id == selected_student_id:
                # Izzy akan menambahkan tombol di sini untuk 'belajar', 'nongkrong', dll.
                # Untuk saat ini, biarkan kosong atau tambahkan pilihan default jika perlu
                pass

            # Tambahkan di dalam loop for student in students: di app.py
            # ... (kode sebelumnya)
            # Event: Tugas Deadline (misal, setiap 2 minggu ada tugas)
            if week % 2 == 0 and np.random.rand() < 0.7: # 70% kemungkinan ada tugas setiap 2 minggu
                student.handle_event("tugas_deadline")

            # Event: Ajakan Nongkrong
            if np.random.rand() < 0.3: # 30% kemungkinan ada ajakan nongkrong
                student.handle_event("nongkrong_ajakan")

            # Event: Rapat Organisasi
            if np.random.rand() < 0.15: # 15% kemungkinan ada rapat organisasi
                student.handle_event("rapat_organisasi")

            # Event: Sakit (jarang terjadi)
            if np.random.rand() < 0.02: # 2% kemungkinan sakit
                student.handle_event("sakit")
            # ... tambahkan event lain di sini

        # --- Pemicu Evolusi (Akhir Semester) ---
        if (week + 1) % 16 == 0: # Setiap akhir semester
            st.write("--- Akhir Semester: Evaluasi & Evolusi Strategi ---")
            # Di dalam loop simulasi, pada bagian pemicu evolusi
            if (week + 1) % 16 == 0: # Setiap akhir semester
                st.write("--- Akhir Semester: Evaluasi & Evolusi Strategi ---")
                students = evolve_strategies(students) # Update list students dengan yang baru
            # Contoh: evolve_strategies(students)

    # --- Visualisasi (Domain Izzy) ---
    st.header("Hasil Simulasi")
    
    # Plot untuk mahasiswa yang dipilih
    st.subheader(f"Detail Mahasiswa {selected_student_id}")
    df_history = pd.DataFrame(selected_student.history)
    fig, ax = plt.subplots(3, 1, figsize=(10, 8))
    ax[0].plot(df_history['day'], df_history['ipk'])
    ax[0].set_ylabel("IPK")
    ax[1].plot(df_history['day'], df_history['stress'], color='red')
    ax[1].set_ylabel("Stress")
    ax[2].plot(df_history['day'], df_history['energy'], color='green')
    ax[2].set_ylabel("Energy")
    st.pyplot(fig)

    # Plot agregat (Izzy dapat menambahkan lebih banyak)
    final_ipks = [s.ipk for s in students]
    st.subheader("Distribusi IPK Akhir Mahasiswa")
    fig2, ax2 = plt.subplots()
    ax2.hist(final_ipks, bins=10)
    ax2.set_xlabel("IPK")
    ax2.set_ylabel("Jumlah Mahasiswa")
    st.pyplot(fig2)