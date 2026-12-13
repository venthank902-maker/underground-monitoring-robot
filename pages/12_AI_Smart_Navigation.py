
import streamlit as st
import random
import heapq

st.set_page_config(
    page_title="AI Smart Navigation",
    page_icon="🧭",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f4f7fc;
}
.metric-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #dce8f5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
}
.metric-title {
    color: #64748b;
    font-size: 14px;
}
.metric-value {
    color: #123d70;
    font-size: 25px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "nav_grid" not in st.session_state:
    st.session_state.nav_grid = [
        [0,0,0,0,0,0,0,0],
        [0,1,1,0,0,1,0,0],
        [0,0,0,0,0,1,0,0],
        [1,1,0,1,0,0,0,1],
        [0,0,0,1,0,1,0,0],
        [0,1,0,0,0,0,0,0],
        [0,0,0,1,1,0,1,0],
        [0,0,0,0,0,0,0,0]
    ]

if "nav_path" not in st.session_state:
    st.session_state.nav_path = []

if "nav_status" not in st.session_state:
    st.session_state.nav_status = "Ready"

if "nav_position" not in st.session_state:
    st.session_state.nav_position = (0, 0)

if "nav_step" not in st.session_state:
    st.session_state.nav_step = 0


# ---------------- PATH FINDING ----------------
def find_path(grid, start, goal):

    rows = len(grid)
    cols = len(grid[0])

    queue = [(0, start)]
    visited = set()
    parent = {}
    cost = {start: 0}

    while queue:

        _, current = heapq.heappop(queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            break

        r, c = current

        neighbors = [
            (r+1, c),
            (r-1, c),
            (r, c+1),
            (r, c-1)
        ]

        for nr, nc in neighbors:

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] == 1:
                continue

            new_cost = cost[current] + 1

            if (nr, nc) not in cost or new_cost < cost[(nr, nc)]:

                cost[(nr, nc)] = new_cost
                parent[(nr, nc)] = current

                heuristic = abs(nr-goal[0]) + abs(nc-goal[1])

                heapq.heappush(
                    queue,
                    (new_cost + heuristic, (nr, nc))
                )

    if goal not in cost:
        return []

    path = []
    current = goal

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path


# ---------------- HEADER ----------------
st.title("🧭 AI-Based Smart Robot Navigation")

st.caption(
    "Software-based autonomous underground robot navigation simulation"
)

st.info(
    "The robot uses A* pathfinding to find a route while avoiding simulated obstacles."
)

# ---------------- SETTINGS ----------------
st.subheader("⚙️ Navigation Settings")

col1, col2 = st.columns(2)

with col1:
    start_row = st.selectbox(
        "Start Row",
        range(8),
        index=0
    )

    start_col = st.selectbox(
        "Start Column",
        range(8),
        index=0
    )

with col2:
    goal_row = st.selectbox(
        "Destination Row",
        range(8),
        index=7
    )

    goal_col = st.selectbox(
        "Destination Column",
        range(8),
        index=7
    )

start = (start_row, start_col)
goal = (goal_row, goal_col)

# ---------------- GENERATE PATH ----------------
if st.button("🔍 Find Safe Path", use_container_width=True):

    grid = st.session_state.nav_grid

    if grid[start[0]][start[1]] == 1:
        st.error("Start position contains an obstacle.")

    elif grid[goal[0]][goal[1]] == 1:
        st.error("Destination contains an obstacle.")

    else:
        path = find_path(grid, start, goal)

        if path:
            st.session_state.nav_path = path
            st.session_state.nav_position = start
            st.session_state.nav_step = 0
            st.session_state.nav_status = "Path Found"
            st.success("Safe path successfully generated!")

        else:
            st.session_state.nav_path = []
            st.session_state.nav_status = "No Path Available"
            st.error("No safe path found.")


# ---------------- ROBOT MOVEMENT ----------------
if st.session_state.nav_path:

    st.subheader("🤖 Robot Movement")

    if st.button("▶️ Move Robot One Step", use_container_width=True):

        path = st.session_state.nav_path

        if st.session_state.nav_step < len(path) - 1:

            st.session_state.nav_step += 1

            st.session_state.nav_position = path[
                st.session_state.nav_step
            ]

            if st.session_state.nav_step == len(path) - 1:
                st.session_state.nav_status = "Destination Reached"
            else:
                st.session_state.nav_status = "Moving"

        st.rerun()

    if st.button("⏩ Auto Complete Journey", use_container_width=True):

        st.session_state.nav_step = len(st.session_state.nav_path) - 1

        st.session_state.nav_position = st.session_state.nav_path[-1]

        st.session_state.nav_status = "Destination Reached"

        st.rerun()


# ---------------- GRID VISUALIZATION ----------------
st.markdown("---")
st.subheader("🗺️ Underground Navigation Map")

grid = st.session_state.nav_grid
path = st.session_state.nav_path
position = st.session_state.nav_position

for r in range(8):

    cols = st.columns(8)

    for c in range(8):

        cell = (r, c)

        if cell == position:
            symbol = "🤖"
            color = "#dbeafe"

        elif cell == start:
            symbol = "🟢"
            color = "#dcfce7"

        elif cell == goal:
            symbol = "🏁"
            color = "#fef3c7"

        elif grid[r][c] == 1:
            symbol = "🧱"
            color = "#fee2e2"

        elif cell in path:
            symbol = "🟡"
            color = "#fef9c3"

        else:
            symbol = "⬜"
            color = "#ffffff"

        cols[c].markdown(
            f"""
            <div style="
                background:{color};
                border:1px solid #cbd5e1;
                border-radius:8px;
                height:48px;
                display:flex;
                align-items:center;
                justify-content:center;
                font-size:22px;
                margin:2px;">
                {symbol}
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------- STATUS ----------------
st.markdown("---")
st.subheader("📡 Navigation Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Robot Status",
        st.session_state.nav_status
    )

with col2:
    st.metric(
        "Current Position",
        str(st.session_state.nav_position)
    )

with col3:
    st.metric(
        "Path Distance",
        max(len(path)-1, 0)
    )

# ---------------- LEGEND ----------------
st.markdown("""
**Map Legend**

- 🤖 Robot Position
- 🟢 Starting Point
- 🏁 Destination
- 🧱 Obstacle
- 🟡 Calculated Path
- ⬜ Free Space
""")

# ---------------- RESET ----------------
st.markdown("---")

if st.button("🔄 Reset Navigation", use_container_width=True):

    st.session_state.nav_path = []
    st.session_state.nav_step = 0
    st.session_state.nav_position = (0, 0)
    st.session_state.nav_status = "Ready"

    st.rerun()
