
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="OS Algorithm Simulator",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. LOAD CSS
# ==========================================================

try:
    with open("style.css", "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    st.warning("style.css not found in the project folder.")


# ==========================================================
# 3. PAGE REPLACEMENT ALGORITHMS
# ==========================================================

def fifo(reference, capacity):
    frames = []
    steps = []
    faults = 0
    pointer = 0

    for page in reference:
        if page in frames:
            status = "Hit"
        else:
            faults += 1
            status = "Fault"

            if len(frames) < capacity:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer + 1) % capacity

        steps.append({
            "Page": page,
            "Frames": frames.copy(),
            "Status": status,
            "Page Faults": faults
        })

    return steps, faults


def lru(reference, capacity):
    frames = []
    last_used = {}
    steps = []
    faults = 0

    for index, page in enumerate(reference):
        if page in frames:
            status = "Hit"
        else:
            faults += 1
            status = "Fault"

            if len(frames) < capacity:
                frames.append(page)
            else:
                victim = min(
                    frames,
                    key=lambda x: last_used[x]
                )
                frames[frames.index(victim)] = page

        last_used[page] = index

        steps.append({
            "Page": page,
            "Frames": frames.copy(),
            "Status": status,
            "Page Faults": faults
        })

    return steps, faults


def optimal(reference, capacity):
    frames = []
    steps = []
    faults = 0

    for index, page in enumerate(reference):
        if page in frames:
            status = "Hit"
        else:
            faults += 1
            status = "Fault"

            if len(frames) < capacity:
                frames.append(page)
            else:
                future = reference[index + 1:]

                next_use = {}
                for frame in frames:
                    if frame in future:
                        next_use[frame] = future.index(frame)
                    else:
                        next_use[frame] = float("inf")

                victim = max(
                    frames,
                    key=lambda x: next_use[x]
                )
                frames[frames.index(victim)] = page

        steps.append({
            "Page": page,
            "Frames": frames.copy(),
            "Status": status,
            "Page Faults": faults
        })

    return steps, faults


def create_page_table(steps, capacity):
    rows = []

    for index, step in enumerate(steps, start=1):
        row = {
            "Step": index,
            "Page": step["Page"]
        }

        for frame_number in range(capacity):
            if frame_number < len(step["Frames"]):
                row[f"Frame {frame_number + 1}"] = (
                    step["Frames"][frame_number]
                )
            else:
                row[f"Frame {frame_number + 1}"] = "-"

        row["Status"] = step["Status"]
        row["Total Faults"] = step["Page Faults"]
        rows.append(row)

    return pd.DataFrame(rows)


# ==========================================================
# 4. DISK SCHEDULING ALGORITHMS
# ==========================================================

def calculate_movement(sequence):
    return sum(
        abs(sequence[i] - sequence[i - 1])
        for i in range(1, len(sequence))
    )


def fcfs(requests, head):
    sequence = [head] + requests.copy()
    return sequence, None, calculate_movement(sequence)


def sstf(requests, head):
    pending = requests.copy()
    sequence = [head]
    current = head

    while pending:
        nearest = min(
            pending,
            key=lambda x: abs(x - current)
        )

        sequence.append(nearest)
        current = nearest
        pending.remove(nearest)

    return sequence, None, calculate_movement(sequence)


def scan(requests, head, disk_size, direction):
    left = sorted(
        [r for r in requests if r < head],
        reverse=True
    )
    right = sorted(
        [r for r in requests if r >= head]
    )

    sequence = [head]

    if direction == "Right":
        sequence.extend(right)

        if left:
            if sequence[-1] != disk_size - 1:
                sequence.append(disk_size - 1)
            sequence.extend(left)

    else:
        sequence.extend(left)

        if right:
            if sequence[-1] != 0:
                sequence.append(0)
            sequence.extend(right)

    return sequence, None, calculate_movement(sequence)


def create_disk_table(sequence):
    rows = []

    for index, cylinder in enumerate(sequence):
        movement = (
            0 if index == 0
            else abs(cylinder - sequence[index - 1])
        )

        rows.append({
            "Step": index,
            "Head Position": cylinder,
            "Movement": movement
        })

    return pd.DataFrame(rows)


# ==========================================================
# 5. SIDEBAR
# ==========================================================

st.sidebar.markdown("""
<div class="sidebar-brand">
    <div class="sidebar-logo">🚀</div>
    <div class="sidebar-title">OS SIMULATOR</div>
    <div class="sidebar-subtitle">Operating Systems Mini Project</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Page Replacement",
        "Disk Scheduling"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Algorithms Available")

st.sidebar.markdown("""
📄 FIFO

📄 LRU

📄 Optimal

💽 FCFS

💽 SSTF

💽 SCAN
""")

st.sidebar.divider()
st.sidebar.caption("Built with Python and Streamlit")


# ==========================================================
# 6. DASHBOARD
# ==========================================================

if menu == "Dashboard":

    st.html("""
    <div class="hero-banner">
        <div class="hero-tag">
            OPERATING SYSTEMS MINI PROJECT
        </div>

        <h1>Welcome to OS Simulator 🚀</h1>

        <p>
            Explore, simulate and compare essential Operating
            Systems algorithms through interactive visualizations.
        </p>

        <div class="hero-bottom">
            <span>📄 Memory Management</span>
            <span>💽 Disk Management</span>
            <span>📊 Performance Analysis</span>
        </div>
    </div>
    """)

    st.markdown("## Project Overview")
    st.caption("A quick overview of the simulator.")

    col1, col2, col3, col4 = st.columns(4)

    stats = [
        ("⚙️", "06", "Total Algorithms"),
        ("📚", "02", "Main Modules"),
        ("📊", "06", "Algorithm Options"),
        ("🐍", "Python", "Core Technology")
    ]

    for col, stat in zip(
        [col1, col2, col3, col4], stats
    ):
        with col:
            st.html(f"""
            <div class="stat-card">
                <div class="stat-icon">{stat[0]}</div>
                <div class="stat-number">{stat[1]}</div>
                <div class="stat-label">{stat[2]}</div>
            </div>
            """)

    st.divider()
    st.markdown("## Explore Simulation Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.html("""
        <div class="module-card memory-card">
            <div class="module-icon">📄</div>
            <div class="module-tag">MODULE 01</div>
            <h2>Page Replacement</h2>
            <p>
                Understand how operating systems manage memory
                and replace pages when available frames are full.
            </p>
            <div class="algorithm-list">
                <span>FIFO</span>
                <span>LRU</span>
                <span>Optimal</span>
            </div>
            <div class="module-footer">
                Memory Management · Page Fault Analysis
            </div>
        </div>
        """)

    with col2:
        st.html("""
        <div class="module-card disk-card">
            <div class="module-icon">💽</div>
            <div class="module-tag">MODULE 02</div>
            <h2>Disk Scheduling</h2>
            <p>
                Explore how disk requests are ordered to
                reduce total disk head movement.
            </p>
            <div class="algorithm-list">
                <span>FCFS</span>
                <span>SSTF</span>
                <span>SCAN</span>
            </div>
            <div class="module-footer">
                Disk Management · Head Movement Analysis
            </div>
        </div>
        """)

    st.divider()
    st.markdown("## Algorithm Reference")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📄 Page Replacement")
        st.markdown("""
        | Algorithm | Working Principle |
        |---|---|
        | FIFO | Replaces the oldest page |
        | LRU | Replaces the least recently used page |
        | Optimal | Replaces the page needed farthest in future |
        """)

    with col2:
        st.markdown("### 💽 Disk Scheduling")
        st.markdown("""
        | Algorithm | Working Principle |
        |---|---|
        | FCFS | Processes requests in arrival order |
        | SSTF | Selects the nearest pending request |
        | SCAN | Moves to disk boundary and reverses |
        """)

    st.divider()
    st.markdown("## Technology Stack")

    tech1, tech2, tech3, tech4 = st.columns(4)

    for col, name, description in [
        (tech1, "🐍 Python", "Programming Language"),
        (tech2, "⚡ Streamlit", "Web Application"),
        (tech3, "🐼 Pandas", "Data Processing"),
        (tech4, "📈 Matplotlib", "Data Visualization")
    ]:
        with col:
            st.markdown(f"**{name}**")
            st.caption(description)


# ==========================================================
# 7. PAGE REPLACEMENT INTERFACE
# ==========================================================

elif menu == "Page Replacement":

    st.header("📄 Page Replacement Simulator")
    st.write(
        "Compare FIFO, LRU and Optimal page replacement algorithms."
    )
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        reference_input = st.text_input(
            "Reference String",
            "7 0 1 2 0 3 0 4 2 3 0 3 2"
        )

    with col2:
        capacity = st.number_input(
            "Number of Frames",
            min_value=1,
            max_value=20,
            value=3,
            step=1
        )

    if st.button(
        "▶ Run Page Replacement",
        type="primary",
        use_container_width=True
    ):
        try:
            reference = [
                int(x)
                for x in reference_input.replace(",", " ").split()
            ]

            if not reference:
                st.error("Please enter a reference string.")

            elif any(x < 0 for x in reference):
                st.error("Page numbers must be non-negative.")

            else:
                results = {
                    "FIFO": fifo(reference, capacity),
                    "LRU": lru(reference, capacity),
                    "Optimal": optimal(reference, capacity)
                }

                st.subheader("📊 Performance Comparison")
                columns = st.columns(3)

                for col, (name, result) in zip(
                    columns, results.items()
                ):
                    faults = result[1]
                    hits = len(reference) - faults

                    with col:
                        st.metric(name, f"{faults} Faults")
                        st.caption(f"Page Hits: {hits}")

                chart = pd.DataFrame({
                    "Algorithm": list(results.keys()),
                    "Page Faults": [
                        result[1] for result in results.values()
                    ]
                }).set_index("Algorithm")

                st.subheader("Page Fault Comparison")
                st.bar_chart(chart, color="#60A5FA")

                st.subheader("📋 Step-by-Step Execution")

                for name, result in results.items():
                    with st.expander(
                        f"{name} – {result[1]} Page Faults"
                    ):
                        st.dataframe(
                            create_page_table(result[0], capacity),
                            use_container_width=True,
                            hide_index=True
                        )

                best = min(
                    results,
                    key=lambda x: results[x][1]
                )

                st.success(
                    f"{best} produced the fewest page faults: "
                    f"{results[best][1]}"
                )

        except ValueError:
            st.error(
                "Invalid input. Enter integers separated by "
                "spaces or commas."
            )


# ==========================================================
# 8. DISK SCHEDULING INTERFACE
# ==========================================================

elif menu == "Disk Scheduling":

    st.header("💽 Disk Scheduling Simulator")
    st.write(
        "Compare FCFS, SSTF and SCAN using the same "
        "disk request queue and initial head position."
    )
    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        request_input = st.text_input(
            "Disk Request Queue",
            "98 183 37 122 14 124 65 67"
        )

    with col2:
        head = st.number_input(
            "Initial Head Position",
            min_value=0,
            value=53
        )

    with col3:
        disk_size = st.number_input(
            "Total Disk Cylinders",
            min_value=2,
            value=200
        )

    direction = st.radio(
        "SCAN Direction",
        ["Right", "Left"],
        horizontal=True
    )

    if st.button(
        "▶ Run Disk Scheduling",
        type="primary",
        use_container_width=True
    ):
        try:
            requests = [
                int(x)
                for x in request_input.replace(",", " ").split()
            ]

            if not requests:
                st.error("Please enter disk requests.")

            elif any(
                r < 0 or r >= disk_size for r in requests
            ):
                st.error(
                    f"Requests must be between 0 and {disk_size - 1}."
                )

            elif head >= disk_size:
                st.error(
                    "Initial head position is outside the disk."
                )

            else:
                results = {
                    "FCFS": fcfs(requests, head),
                    "SSTF": sstf(requests, head),
                    "SCAN": scan(
                        requests, head, disk_size, direction
                    )
                }

                st.subheader("Service Sequences")

                for name, result in results.items():
                    st.markdown(
                        f"**{name}:** "
                        + " → ".join(map(str, result[0]))
                    )

                st.subheader("📊 Head Movement Comparison")
                columns = st.columns(3)

                for col, (name, result) in zip(
                    columns, results.items()
                ):
                    with col:
                        st.metric(
                            name,
                            f"{result[2]} Cylinders"
                        )

                chart = pd.DataFrame({
                    "Algorithm": list(results.keys()),
                    "Head Movement": [
                        result[2] for result in results.values()
                    ]
                }).set_index("Algorithm")

                st.bar_chart(chart, color="#A78BFA")

                st.subheader("📋 Step-by-Step Disk Movement")

                for name, result in results.items():
                    with st.expander(
                        f"{name} – {result[2]} Cylinders"
                    ):
                        st.dataframe(
                            create_disk_table(result[0]),
                            use_container_width=True,
                            hide_index=True
                        )

                        fig, ax = plt.subplots(figsize=(10, 3.5))
                        ax.plot(
                            range(len(result[0])),
                            result[0],
                            marker="o",
                            linewidth=2
                        )

                        ax.set_title(
                            f"{name} Disk Head Movement"
                        )
                        ax.set_xlabel("Step")
                        ax.set_ylabel("Cylinder Number")
                        ax.grid(True, alpha=0.3)

                        fig.patch.set_alpha(0)
                        ax.set_facecolor("#151D32")
                        ax.tick_params(colors="#CBD5E1")
                        ax.xaxis.label.set_color("#CBD5E1")
                        ax.yaxis.label.set_color("#CBD5E1")
                        ax.title.set_color("#F1F5F9")

                        for spine in ax.spines.values():
                            spine.set_color("#354764")

                        st.pyplot(fig, use_container_width=True)
                        plt.close(fig)

                best = min(
                    results,
                    key=lambda x: results[x][2]
                )

                st.success(
                    f"{best} has the lowest head movement: "
                    f"{results[best][2]} cylinders."
                )

                st.caption(
                    "Head movement is measured in cylinders. "
                    "Actual seek time requires additional disk hardware parameters."
                )

        except ValueError:
            st.error(
                "Invalid input. Enter disk requests as integers "
                "separated by spaces or commas."
            )


# ==========================================================
# 9. FOOTER
# ==========================================================

st.divider()

st.html("""
<div class="dashboard-footer">
    <p>OPERATING SYSTEMS MINI PROJECT</p>
    <span>
        Page Replacement and Disk Scheduling Simulator
        <br>
        Built with Python | Streamlit | Pandas | Matplotlib
    </span>
</div>
""")
