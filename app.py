import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from student import Student

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Evolusi Strategi Mahasiswa",
    layout="wide"
)

st.title("🎓 Evolusi Strategi Mahasiswa dalam Bertahan Hidup di Dunia Perkuliahan")

st.markdown("""
Simulasi Agent-Based Modeling (ABM) yang memodelkan bagaimana mahasiswa
beradaptasi terhadap tekanan akademik dan sosial selama perkuliahan.
""")

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.header("Parameter Simulasi")

NUM_STUDENTS = 200
NUM_SEMESTERS = 4
WEEKS_PER_SEMESTER = 16

competition_frequency = st.sidebar.slider(
    "Frekuensi Kompetisi",
    0.0,
    1.0,
    0.10,
    0.05
)

organization_frequency = st.sidebar.slider(
    "Frekuensi Organisasi",
    0.0,
    1.0,
    0.20,
    0.05
)

selected_student_id = st.sidebar.slider(
    "Pilih Mahasiswa",
    0,
    NUM_STUDENTS - 1,
    0
)

# ==================================================
# INITIALIZATION
# ==================================================

def initialize_students():

    students = []

    strategies = (
        ["Akademis"] * 50 +
        ["Organisasi"] * 50 +
        ["Kompetitif"] * 50 +
        ["Seimbang"] * 50
    )

    np.random.shuffle(strategies)

    for i in range(NUM_STUDENTS):
        students.append(Student(i, strategies[i]))

    return students

# ==================================================
# ADAPTATION
# ==================================================

def adapt_population(students):

    successful_students = [
        s for s in students
        if s.ipk >= 3.5
        and s.stress < 60
        and s.energy > 30
    ]

    struggling_students = [
        s for s in students
        if s.ipk < 2.0
    ]

    if len(successful_students) == 0:
        return

    for student in struggling_students:

        mentor = np.random.choice(successful_students)

        student.adapt_strategy(
            mentor.strategy
        )

# ==================================================
# MAIN SIMULATION
# ==================================================

if st.button("▶ Jalankan Simulasi"):

    students = initialize_students()

    population_history = []

    total_weeks = NUM_SEMESTERS * WEEKS_PER_SEMESTER

    week_counter = 0

    for semester in range(NUM_SEMESTERS):

        for week in range(WEEKS_PER_SEMESTER):

            week_counter += 1

            for student in students:

                student.update_weekly()

                # Strategy behavior
                student.apply_strategy_behavior()

                # Assignment
                assignments = np.random.poisson(2)

                if assignments > 0:
                    student.assignment_event(assignments)

                # Quiz
                if np.random.random() < 0.15:
                    student.quiz_event()

                # Hangout
                if np.random.random() < 0.30:
                    student.hangout_event()

                # Organization
                if np.random.random() < organization_frequency:
                    student.organization_event()

                # Competition
                if np.random.random() < competition_frequency:
                    student.competition_event()

                # Sick
                if np.random.random() < 0.03:
                    student.sick_event()

                # GPA update
                student.update_ipk()

                # Save history
                student.save_history(week_counter)

            avg_ipk = np.mean([s.ipk for s in students])
            avg_stress = np.mean([s.stress for s in students])
            avg_energy = np.mean([s.energy for s in students])

            burnout_count = len([
                s for s in students
                if s.is_burnout()
            ])

            population_history.append({
                "week": week_counter,
                "avg_ipk": avg_ipk,
                "avg_stress": avg_stress,
                "avg_energy": avg_energy,
                "burnout_count": burnout_count
            })

        adapt_population(students)

    # ==================================================
    # RESULTS
    # ==================================================

    st.success("Simulasi selesai.")

    population_df = pd.DataFrame(population_history)

    selected_student = students[selected_student_id]

    student_df = pd.DataFrame(
        selected_student.history
    )

    # ==========================================
    # POPULATION METRICS
    # ==========================================

    st.header("📊 Statistik Populasi")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Rata-rata IPK",
        round(population_df["avg_ipk"].iloc[-1], 2)
    )

    col2.metric(
        "Rata-rata Stress",
        round(population_df["avg_stress"].iloc[-1], 1)
    )

    col3.metric(
        "Rata-rata Energy",
        round(population_df["avg_energy"].iloc[-1], 1)
    )

    col4.metric(
        "Burnout",
        int(population_df["burnout_count"].iloc[-1])
    )

    # ==========================================
    # POPULATION TREND
    # ==========================================

    st.header("📈 Perkembangan Populasi")

    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        population_df["week"],
        population_df["avg_ipk"],
        label="IPK"
    )

    ax.plot(
        population_df["week"],
        population_df["avg_stress"],
        label="Stress"
    )

    ax.plot(
        population_df["week"],
        population_df["avg_energy"],
        label="Energy"
    )

    ax.legend()

    st.pyplot(fig)

    # ==========================================
    # STUDENT DETAIL
    # ==========================================

    st.header(f"👤 Detail Mahasiswa {selected_student_id}")

    fig2, ax2 = plt.subplots(
        3,
        1,
        figsize=(10,8)
    )

    ax2[0].plot(
        student_df["week"],
        student_df["ipk"]
    )

    ax2[0].set_ylabel("IPK")

    ax2[1].plot(
        student_df["week"],
        student_df["stress"]
    )

    ax2[1].set_ylabel("Stress")

    ax2[2].plot(
        student_df["week"],
        student_df["energy"]
    )

    ax2[2].set_ylabel("Energy")

    st.pyplot(fig2)

    # ==========================================
    # STRATEGY DISTRIBUTION
    # ==========================================

    st.header("🧬 Distribusi Strategi Akhir")

    strategy_counts = pd.Series(
        [s.strategy for s in students]
    ).value_counts()

    fig3, ax3 = plt.subplots()

    ax3.pie(
        strategy_counts.values,
        labels=strategy_counts.index,
        autopct="%1.1f%%"
    )

    st.pyplot(fig3)

    # ==========================================
    # GPA DISTRIBUTION
    # ==========================================

    st.header("🎓 Distribusi IPK Akhir")

    final_ipk = [
        s.ipk
        for s in students
    ]

    fig4, ax4 = plt.subplots()

    ax4.hist(
        final_ipk,
        bins=15
    )

    ax4.set_xlabel("IPK")
    ax4.set_ylabel("Jumlah Mahasiswa")

    st.pyplot(fig4)

    # ==========================================
    # ACHIEVEMENT TABLE
    # ==========================================

    st.header("🏆 Ringkasan Hasil")

    result_df = pd.DataFrame({
        "IPK": [s.ipk for s in students],
        "Strategy": [s.strategy for s in students],
        "Achievements": [s.achievement_count for s in students],
        "Organization Points": [s.organization_points for s in students],
        "Competition Points": [s.competition_points for s in students]
    })

    st.dataframe(result_df.describe())