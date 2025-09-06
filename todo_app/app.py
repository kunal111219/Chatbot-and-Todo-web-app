\
import os
import streamlit as st
from datetime import date
from storage import list_tasks, add_task, update_task, delete_task, add_subtasks
from ai import can_use_ai, generate_subtasks

st.set_page_config(page_title="To-Do Manager (CRUD + AI)", layout="wide")

st.title("✅ To‑Do Manager (CRUD + AI)")
st.caption("Create, read, update, delete tasks — and auto‑generate subtasks with AI.")

with st.sidebar:
    st.subheader("Filters")
    status_filter = st.selectbox("Status", ["All", "Todo", "In Progress", "Done"], index=0)
    priority_filter = st.selectbox("Priority", ["All", "Low", "Medium", "High"], index=0)
    st.divider()
    if not can_use_ai():
        st.info("Set OPENAI_API_KEY to enable AI features.", icon="🔑")

# Add task
with st.expander("➕ Add a new task", expanded=True):
    with st.form("add_task"):
        c1, c2 = st.columns([2, 1])
        with c1:
            title = st.text_input("Title", placeholder="e.g., Prepare demo video")
            description = st.text_area("Description", placeholder="Optional details...")
        with c2:
            due_date = st.date_input("Due Date", value=date.today())
            priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=1)
            status = st.selectbox("Status", ["Todo", "In Progress", "Done"], index=0)
        submitted = st.form_submit_button("Add Task")
        if submitted:
            if title.strip():
                add_task(title, description, due_date.isoformat(), priority, status)
                st.success("Task added.")
                st.rerun()
            else:
                st.warning("Title is required.")

# List & manage tasks
tasks = list_tasks()
def apply_filters(ts):
    out = ts
    if status_filter != "All":
        out = [t for t in out if t["status"] == status_filter]
    if priority_filter != "All":
        out = [t for t in out if t["priority"] == priority_filter]
    return out

for t in apply_filters(tasks):
    with st.container():
        st.markdown("---")
        c1, c2, c3, c4 = st.columns([3, 2, 2, 1])
        with c1:
            st.markdown(f"**#{t['id']} – {t['title']}**")
            st.caption(t.get("description", ""))
            if t.get("subtasks"):
                st.markdown("**Subtasks:**")
                for i, s in enumerate(t["subtasks"], 1):
                    st.checkbox(f"{i}. {s['title']}", value=s.get("done", False), key=f"chk-{t['id']}-{i}")

        with c2:
            st.text_input("Due Date (YYYY-MM-DD)", value=t.get("due_date", ""), key=f"due-{t['id']}")
            st.selectbox("Priority", ["Low", "Medium", "High"], index=["Low","Medium","High"].index(t["priority"]), key=f"pri-{t['id']}")
            st.selectbox("Status", ["Todo", "In Progress", "Done"], index=["Todo","In Progress","Done"].index(t["status"]), key=f"sta-{t['id']}")

        with c3:
            st.text_area("Edit Title / Description", value=f"{t['title']}\n{t.get('description','')}", key=f"edit-{t['id']}")
            if can_use_ai():
                with st.popover("✨ Auto‑generate subtasks"):
                    goal = st.text_input("Describe the goal", placeholder="e.g., Prepare internship submission package", key=f"goal-{t['id']}")
                    if st.button("Generate", key=f"gen-{t['id']}"):
                        subs = generate_subtasks(goal or t['title'])
                        if subs:
                            add_subtasks(t["id"], subs)
                            st.success(f"Added {len(subs)} subtasks.")
                            st.rerun()

        with c4:
            if st.button("💾 Save", key=f"save-{t['id']}"):
                # Parse edited title/desc
                raw = st.session_state.get(f"edit-{t['id']}","").split("\n", 1)
                new_title = raw[0].strip() if raw else t["title"]
                new_desc = raw[1].strip() if len(raw) > 1 else t.get("description","")
                new_due = st.session_state.get(f"due-{t['id']}") or ""
                new_pri = st.session_state.get(f"pri-{t['id']}") or t["priority"]
                new_sta = st.session_state.get(f"sta-{t['id']}") or t["status"]
                update_task(t["id"], title=new_title, description=new_desc, due_date=new_due, priority=new_pri, status=new_sta)
                st.success("Saved.")
                st.rerun()
            if st.button("🗑️ Delete", type="secondary", key=f"del-{t['id']}"):
                delete_task(t["id"])
                st.warning("Task deleted.")
                st.rerun()
