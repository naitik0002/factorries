import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time

# Configure page
st.set_page_config(
    page_title="NeuroWork AI | Employee Management",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for futuristic design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #ffffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    .main-header {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00f5ff, #ff006e, #8338ec);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        text-shadow: 0 0 30px rgba(0, 245, 255, 0.5);
        margin-bottom: 2rem;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { filter: drop-shadow(0 0 20px #00f5ff); }
        to { filter: drop-shadow(0 0 30px #ff006e); }
    }
    
    .metric-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0, 245, 255, 0.2);
    }
    
    .neon-button {
        background: linear-gradient(45deg, #00f5ff, #ff006e);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 50px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 0 20px rgba(0, 245, 255, 0.3);
    }
    
    .neon-button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 30px rgba(255, 0, 110, 0.5);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(0, 245, 255, 0.3);
        border-radius: 10px;
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(0, 245, 255, 0.3);
        border-radius: 10px;
        color: white;
    }
    
    .data-table {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        overflow: hidden;
        backdrop-filter: blur(10px);
    }
    
    .hologram-effect {
        position: relative;
        overflow: hidden;
    }
    
    .hologram-effect::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 245, 255, 0.2), transparent);
        animation: scan 3s infinite;
    }
    
    @keyframes scan {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .status-active {
        color: #00ff88;
        text-shadow: 0 0 10px #00ff88;
    }
    
    .status-inactive {
        color: #ff4444;
        text-shadow: 0 0 10px #ff4444;
    }
    
    .futuristic-container {
        background: linear-gradient(135deg, rgba(0, 245, 255, 0.1) 0%, rgba(255, 0, 110, 0.1) 100%);
        border: 1px solid rgba(0, 245, 255, 0.3);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        backdrop-filter: blur(15px);
    }
    
    .ai-badge {
        display: inline-block;
        background: linear-gradient(45deg, #8338ec, #3a86ff);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: bold;
        margin: 0.5rem;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.7; }
        100% { opacity: 1; }
    }
</style>
""", unsafe_allow_html=True)

# Employee Class
class Employee:
    def __init__(self, employee_id, name, role, hourly_rate):
        self.employee_id = employee_id
        self.name = name
        self.role = role
        self.hourly_rate = hourly_rate
        self.hours_worked = 0
        self.join_date = datetime.now()
        self.status = "Active"
    
    def add_hours(self, hours):
        self.hours_worked += hours
    
    def calculate_salary(self):
        TAX_RATE = 0.1
        OVERTIME_RATE = 1.5
        if self.hours_worked > 40:
            overtime = (self.hours_worked - 40) * self.hourly_rate * OVERTIME_RATE
            base_pay = 40 * self.hourly_rate
        else:
            overtime = 0
            base_pay = self.hours_worked * self.hourly_rate
        gross = base_pay + overtime
        tax = gross * TAX_RATE
        return gross - tax, gross, tax, overtime
    
    def __str__(self):
        return f"ID: {self.employee_id} | Name: {self.name} | Role: {self.role}"

# Company Class
class Company:
    def __init__(self):
        self.employees = []
        self.next_id = 1
    
    def hire_employee(self, name, role, hourly_rate):
        emp = Employee(self.next_id, name, role, hourly_rate)
        self.employees.append(emp)
        self.next_id += 1
        return f"Employee {name} hired successfully with ID {emp.employee_id}!"
    
    def fire_employee(self, employee_id):
        for emp in self.employees:
            if emp.employee_id == employee_id:
                emp.status = "Terminated"
                return f"Employee {emp.name} (ID: {employee_id}) has been terminated."
        return "Employee not found."
    
    def mark_attendance(self, employee_id, hours):
        for emp in self.employees:
            if emp.employee_id == employee_id and emp.status == "Active":
                emp.add_hours(hours)
                return f"{emp.name} worked {hours} hours (Total: {emp.hours_worked})"
        return "Employee not found or inactive."
    
    def get_active_employees(self):
        return [emp for emp in self.employees if emp.status == "Active"]

# Initialize session state
if 'company' not in st.session_state:
    st.session_state.company = Company()
    # Add some sample data
    st.session_state.company.hire_employee("Alex Chen", "Senior Developer", 85.0)
    st.session_state.company.hire_employee("Maya Patel", "AI Engineer", 95.0)
    st.session_state.company.hire_employee("Jordan Kim", "UX Designer", 75.0)
    st.session_state.company.hire_employee("Sam Rivera", "Data Scientist", 90.0)
    
    # Add some sample hours
    st.session_state.company.mark_attendance(1, 42)
    st.session_state.company.mark_attendance(2, 38)
    st.session_state.company.mark_attendance(3, 45)
    st.session_state.company.mark_attendance(4, 40)

company = st.session_state.company

# Header
st.markdown('<h1 class="main-header">🚀 NEUROWORK AI</h1>', unsafe_allow_html=True)
st.markdown('<div style="text-align: center; font-family: Rajdhani; font-size: 1.2rem; color: #00f5ff; margin-bottom: 3rem;">Advanced Employee Management & Payroll System</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## 🎛️ Control Panel")
    st.markdown('<div class="ai-badge">AI-POWERED</div>', unsafe_allow_html=True)
    
    menu_option = st.selectbox(
        "Select Operation",
        ["🏠 Dashboard", "👥 Hire Employee", "🔥 Terminate Employee", "⏰ Mark Attendance", "💰 Payroll Processing", "📊 Analytics Hub"]
    )

# Main content based on menu selection
if menu_option == "🏠 Dashboard":
    # Dashboard with metrics
    active_employees = company.get_active_employees()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card hologram-effect">
            <h3 style="color: #00f5ff; font-family: Orbitron;">Active Employees</h3>
            <h1 style="color: #ffffff; font-size: 3rem;">{}</h1>
        </div>
        """.format(len(active_employees)), unsafe_allow_html=True)
    
    with col2:
        total_hours = sum(emp.hours_worked for emp in active_employees)
        st.markdown("""
        <div class="metric-card hologram-effect">
            <h3 style="color: #ff006e; font-family: Orbitron;">Total Hours</h3>
            <h1 style="color: #ffffff; font-size: 3rem;">{}</h1>
        </div>
        """.format(total_hours), unsafe_allow_html=True)
    
    with col3:
        total_payroll = sum(emp.calculate_salary()[0] for emp in active_employees)
        st.markdown("""
        <div class="metric-card hologram-effect">
            <h3 style="color: #8338ec; font-family: Orbitron;">Total Payroll</h3>
            <h1 style="color: #ffffff; font-size: 2.5rem;">${:.0f}</h1>
        </div>
        """.format(total_payroll), unsafe_allow_html=True)
    
    with col4:
        avg_rate = sum(emp.hourly_rate for emp in active_employees) / len(active_employees) if active_employees else 0
        st.markdown("""
        <div class="metric-card hologram-effect">
            <h3 style="color: #00ff88; font-family: Orbitron;">Avg Rate</h3>
            <h1 style="color: #ffffff; font-size: 3rem;">${:.0f}</h1>
        </div>
        """.format(avg_rate), unsafe_allow_html=True)
    
    # Employee overview table
    st.markdown("## 👥 Employee Overview")
    if active_employees:
        df_data = []
        for emp in active_employees:
            net_salary, gross, tax, overtime = emp.calculate_salary()
            df_data.append({
                "ID": emp.employee_id,
                "Name": emp.name,
                "Role": emp.role,
                "Rate": f"${emp.hourly_rate}/hr",
                "Hours": emp.hours_worked,
                "Status": "🟢 Active" if emp.status == "Active" else "🔴 Terminated",
                "Net Salary": f"${net_salary:.2f}"
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True)
    
    # Real-time clock
    clock_placeholder = st.empty()
    with clock_placeholder.container():
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.markdown(f"""
        <div style="text-align: center; font-family: Orbitron; font-size: 1.5rem; color: #00f5ff; margin: 2rem 0;">
            🕐 System Time: {current_time}
        </div>
        """, unsafe_allow_html=True)

elif menu_option == "👥 Hire Employee":
    st.markdown("## 🚀 Employee Recruitment Portal")
    
    with st.container():
        st.markdown('<div class="futuristic-container">', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("👤 Employee Name", placeholder="Enter full name...")
            role = st.selectbox("💼 Role", [
                "Senior Developer", "AI Engineer", "Data Scientist", "UX Designer", 
                "Product Manager", "DevOps Engineer", "Cybersecurity Analyst", "ML Engineer"
            ])
        
        with col2:
            hourly_rate = st.number_input("💰 Hourly Rate ($)", min_value=15.0, max_value=200.0, value=50.0, step=5.0)
            
        if st.button("🚀 INITIATE HIRING PROTOCOL", key="hire_btn"):
            if name and role and hourly_rate:
                message = company.hire_employee(name, role, hourly_rate)
                st.success(f"✅ {message}")
                st.balloons()
                time.sleep(1)
                st.rerun()
            else:
                st.error("❌ Please fill all required fields!")
        
        st.markdown('</div>', unsafe_allow_html=True)

elif menu_option == "🔥 Terminate Employee":
    st.markdown("## ⚠️ Employee Termination Protocol")
    
    active_employees = company.get_active_employees()
    
    if active_employees:
        st.markdown('<div class="futuristic-container">', unsafe_allow_html=True)
        
        # Create a more detailed selection
        employee_options = {}
        for emp in active_employees:
            employee_options[f"{emp.name} (ID: {emp.employee_id}) - {emp.role}"] = emp.employee_id
        
        selected_employee = st.selectbox("Select Employee to Terminate", list(employee_options.keys()))
        
        if selected_employee:
            emp_id = employee_options[selected_employee]
            
            st.warning("⚠️ This action will terminate the selected employee.")
            
            if st.button("🔥 CONFIRM TERMINATION", key="fire_btn"):
                message = company.fire_employee(emp_id)
                st.error(f"💔 {message}")
                time.sleep(1)
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No active employees to terminate.")

elif menu_option == "⏰ Mark Attendance":
    st.markdown("## ⏰ Attendance Tracking System")
    
    active_employees = company.get_active_employees()
    
    if active_employees:
        st.markdown('<div class="futuristic-container">', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            employee_options = {}
            for emp in active_employees:
                employee_options[f"{emp.name} (ID: {emp.employee_id})"] = emp.employee_id
            
            selected_employee = st.selectbox("Select Employee", list(employee_options.keys()))
            
        with col2:
            hours = st.number_input("Hours Worked", min_value=0.5, max_value=24.0, value=8.0, step=0.5)
        
        if st.button("📝 RECORD ATTENDANCE", key="attendance_btn"):
            if selected_employee:
                emp_id = employee_options[selected_employee]
                message = company.mark_attendance(emp_id, hours)
                st.success(f"✅ {message}")
                time.sleep(1)
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No active employees found.")

elif menu_option == "💰 Payroll Processing":
    st.markdown("## 💰 Quantum Payroll Processing")
    
    active_employees = company.get_active_employees()
    
    if active_employees:
        st.markdown('<div class="futuristic-container">', unsafe_allow_html=True)
        
        # Payroll summary
        total_gross = 0
        total_tax = 0
        total_net = 0
        
        payroll_data = []
        
        for emp in active_employees:
            net_salary, gross, tax, overtime = emp.calculate_salary()
            total_gross += gross
            total_tax += tax
            total_net += net_salary
            
            payroll_data.append({
                "Employee ID": emp.employee_id,
                "Name": emp.name,
                "Role": emp.role,
                "Hours": emp.hours_worked,
                "Rate": f"${emp.hourly_rate:.2f}",
                "Gross Pay": f"${gross:.2f}",
                "Tax": f"${tax:.2f}",
                "Overtime": f"${overtime:.2f}",
                "Net Salary": f"${net_salary:.2f}"
            })
        
        # Display totals
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("💵 Total Gross", f"${total_gross:.2f}")
        with col2:
            st.metric("🏛️ Total Tax", f"${total_tax:.2f}")
        with col3:
            st.metric("💸 Total Net", f"${total_net:.2f}")
        
        # Payroll table
        st.markdown("### 📊 Detailed Payroll Report")
        df = pd.DataFrame(payroll_data)
        st.dataframe(df, use_container_width=True)
        
        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Payroll Report",
            data=csv,
            file_name=f"payroll_report_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No active employees for payroll processing.")

elif menu_option == "📊 Analytics Hub":
    st.markdown("## 📊 Advanced Analytics Hub")
    
    active_employees = company.get_active_employees()
    
    if active_employees:
        # Create visualizations
        
        # Hours worked by employee
        names = [emp.name for emp in active_employees]
        hours = [emp.hours_worked for emp in active_employees]
        roles = [emp.role for emp in active_employees]
        
        # Bar chart for hours worked
        fig1 = px.bar(
            x=names, y=hours,
            title="Hours Worked by Employee",
            labels={'x': 'Employee', 'y': 'Hours'},
            color=hours,
            color_continuous_scale='Viridis'
        )
        fig1.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='#00f5ff'
        )
        st.plotly_chart(fig1, use_container_width=True)
        
        # Salary distribution
        salaries = [emp.calculate_salary()[0] for emp in active_employees]
        fig2 = px.pie(
            values=salaries, names=names,
            title="Salary Distribution",
            color_discrete_sequence=px.colors.sequential.Plasma
        )
        fig2.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='#ff006e'
        )
        st.plotly_chart(fig2, use_container_width=True)
        
        # Role distribution
        role_counts = {}
        for emp in active_employees:
            role_counts[emp.role] = role_counts.get(emp.role, 0) + 1
        
        fig3 = px.bar(
            x=list(role_counts.keys()), y=list(role_counts.values()),
            title="Employees by Role",
            color=list(role_counts.values()),
            color_continuous_scale='Cividis'
        )
        fig3.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='#8338ec'
        )
        st.plotly_chart(fig3, use_container_width=True)
        
    else:
        st.info("No data available for analytics.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; font-family: Rajdhani; color: #666; margin-top: 2rem;">
    <p>🤖 Powered by NeuroWork AI | Future of Workforce Management</p>
    <p style="font-size: 0.8rem;">© 2024 Advanced Employee Management System</p>
</div>
""", unsafe_allow_html=True)