import streamlit as st
import pandas as pd
import time
import io
from datetime import datetime, timedelta
import random
from detector import FraudDetector

# Page configuration
st.set_page_config(
    page_title="FinGuard - Fraud Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize detector and session state
@st.cache_resource
def load_detector():
    return FraudDetector()

detector = load_detector()

# Initialize session state
if 'analyzed_posts' not in st.session_state:
    st.session_state.analyzed_posts = []

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .high-risk {
        background-color: #ffe6e6;
        border-left-color: #ff4b4b;
    }
    .low-risk {
        background-color: #e6ffe6;
        border-left-color: #00cc44;
    }
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #0e1117;
        color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🛡️ FinGuard Navigation")
page = st.sidebar.selectbox(
    "Choose a section:",
    ["🔍 Fraud Check Tool", "📊 Dashboard", "📡 Market Watch"]
)

# Main header
st.title("🛡️ FinGuard - Securities Fraud Detection System")
st.markdown("*Protecting investors in the digital age - SEBI Safe Space Initiative*")
st.markdown("---")

# PAGE 1: Fraud Check Tool
if page == "🔍 Fraud Check Tool":
    st.header("🔍 Fraud Detection Analysis")
    st.markdown("Analyze social media posts and content for potential securities fraud")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Input form
        with st.form("fraud_check_form"):
            advisor_name = st.text_input("👤 Advisor/Poster Name", placeholder="Enter name to check credentials")
            
            post_text = st.text_area(
                "📝 Post Content", 
                placeholder="Paste the suspicious post content here...",
                height=150
            )
            
            source = st.selectbox(
                "📱 Source Platform",
                ["Twitter", "Telegram", "WhatsApp", "Instagram", "Facebook", "YouTube", "Other"]
            )
            
            url = st.text_input("🔗 URL (Optional)", placeholder="https://example.com/post")
            
            submitted = st.form_submit_button("🚀 Analyze for Fraud", use_container_width=True)
    
    with col2:
        st.info("💡 **How it works:**\n\n"
                "1. **Credential Check**: Verifies if the advisor is registered\n\n"
                "2. **Keyword Analysis**: Scans for suspicious phrases\n\n"
                "3. **Risk Assessment**: Calculates overall threat level")
    
    # Process analysis
    if submitted and post_text:
        with st.spinner("🔍 Analyzing content for fraud indicators..."):
            time.sleep(2)  # Simulate processing time
            
            # Run fraud detection
            result = detector.analyze_post(advisor_name, post_text, source, url)
            
            # Store in session state
            result['timestamp'] = datetime.now()
            st.session_state.analyzed_posts.append(result)
            
            # Display results
            st.markdown("### 📋 Analysis Results")
            
            # Risk severity display
            if result['severity'] == 'HIGH':
                st.error("🚨 **HIGH RISK DETECTED**")
                card_class = "metric-card high-risk"
            else:
                st.success("✅ **LOW RISK**")
                card_class = "metric-card low-risk"
            
            # Results in columns
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("🎯 Risk Score", f"{result['risk_score']}/100")
            
            with col2:
                st.metric("👤 Credential Status", 
                         "✅ Registered" if result['is_registered'] else "❌ Not Found")
            
            with col3:
                st.metric("⚠️ Suspicious Keywords", result['keyword_flags'])
            
            # Detailed breakdown
            with st.expander("📊 Detailed Analysis"):
                st.write("**Credential Check:**")
                if result['is_registered']:
                    st.success(f"✅ {advisor_name} is a registered advisor")
                else:
                    st.warning(f"⚠️ {advisor_name} not found in registered advisors database")
                
                st.write("**Suspicious Patterns Detected:**")
                if result['detected_keywords']:
                    for keyword in result['detected_keywords']:
                        st.warning(f"🔍 Found: '{keyword}'")
                else:
                    st.info("No suspicious keywords detected")

# PAGE 2: Dashboard
elif page == "📊 Dashboard":
    st.header("📊 Fraud Detection Dashboard")
    st.markdown("Overview of analyzed content and risk assessment statistics")
    
    if st.session_state.analyzed_posts:
        # Calculate metrics
        total_posts = len(st.session_state.analyzed_posts)
        high_risk = sum(1 for post in st.session_state.analyzed_posts if post['severity'] == 'HIGH')
        low_risk = total_posts - high_risk
        avg_score = sum(post['risk_score'] for post in st.session_state.analyzed_posts) / total_posts
        
        # Top metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📊 Total Posts Analyzed", total_posts)
        
        with col2:
            st.metric("🚨 High Risk Posts", high_risk, delta=f"{high_risk-low_risk}")
        
        with col3:
            st.metric("✅ Low Risk Posts", low_risk)
        
        with col4:
            st.metric("📈 Average Risk Score", f"{avg_score:.1f}/100")
        
        st.markdown("---")
        
        # Visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Risk Distribution")
            chart_data = pd.DataFrame({
                'Risk Level': ['HIGH', 'LOW'],
                'Count': [high_risk, low_risk]
            })
            st.bar_chart(chart_data.set_index('Risk Level'))
        
        with col2:
            st.subheader("📈 Risk Score Trend")
            df_posts = pd.DataFrame(st.session_state.analyzed_posts)
            df_posts['post_number'] = range(1, len(df_posts) + 1)
            st.line_chart(df_posts.set_index('post_number')['risk_score'])
        
        # Recent analysis table
        st.subheader("📋 Recent Analysis (Last 10 Posts)")
        df_display = pd.DataFrame(st.session_state.analyzed_posts[-10:])
        df_display = df_display[['author', 'source', 'risk_score', 'severity', 'post_preview']]
        df_display['timestamp'] = [post['timestamp'].strftime("%Y-%m-%d %H:%M") 
                                 for post in st.session_state.analyzed_posts[-10:]]
        
        # Color code the severity column
        def color_severity(val):
            color = '#ff4d4d' if val == 'HIGH' else '#00cc44'
            return f'background-color: {color}; color: white; font-weight: bold'
        
        styled_df = df_display.style.applymap(color_severity, subset=['severity'])
        st.dataframe(styled_df, use_container_width=True)
        
        # Download functionality
        st.subheader("💾 Export Data")
        csv_buffer = io.StringIO()
        df_export = pd.DataFrame(st.session_state.analyzed_posts)
        df_export.to_csv(csv_buffer, index=False)
        
        st.download_button(
            label="📥 Download Analysis Results (CSV)",
            data=csv_buffer.getvalue(),
            file_name=f"finguard_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )
        
    else:
        st.info("📊 No analysis data available yet. Please analyze some posts using the Fraud Check Tool first!")

# PAGE 3: Market Watch
elif page == "📡 Market Watch":
    st.header("📡 Market Watch - Live Monitoring")
    st.markdown("Real-time monitoring of suspicious activities across platforms")
    
    # Mock trending posts data
    @st.cache_data(ttl=10)  # Cache for 10 seconds to simulate live updates
    def generate_mock_feed():
        platforms = ['Twitter', 'Telegram', 'WhatsApp', 'Instagram']
        suspicious_posts = [
            "🚀 GUARANTEED 500% returns in 30 days! Join our Telegram for exclusive tips!",
            "CONFIRMED IPO allotment for premium members only. Don't miss out!",
            "My trading strategy never fails! 100% success rate. Contact for paid signals.",
            "Insider information about ABC company merger. Buy now before announcement!",
            "Risk-free investment opportunity. Double your money in 60 days guaranteed!",
            "Join our premium WhatsApp group for sure-shot profitable stock tips!",
            "SEBI approved strategy (NOT!) - Triple your investment this month!",
            "Exclusive broker offering 10x leverage with no margin calls ever!"
        ]
        
        mock_data = []
        for i in range(8):
            score = random.randint(30, 95)
            severity = 'HIGH' if score > 70 else 'LOW'
            mock_data.append({
                'Platform': random.choice(platforms),
                'Author': f"User{random.randint(1000, 9999)}",
                'Post Preview': suspicious_posts[i][:80] + "...",
                'Risk Score': score,
                'Severity': severity,
                'Time': (datetime.now() - timedelta(minutes=random.randint(1, 120))).strftime("%H:%M")
            })
        
        return pd.DataFrame(mock_data)
    
    # Auto-refresh toggle
    auto_refresh = st.checkbox("🔄 Auto-refresh (10 sec intervals)", value=True)
    
    if auto_refresh:
        # Create a placeholder for dynamic updates
        placeholder = st.empty()
        
        # Display refreshing data
        df_feed = generate_mock_feed()
        
        with placeholder.container():
            st.subheader("🚨 Trending Suspicious Posts")
            st.markdown(f"*Last updated: {datetime.now().strftime('%H:%M:%S')}*")
            
            # Color code the dataframe
            def highlight_severity(row):
                if row['Severity'] == 'HIGH':
                    return ['background-color: #ffe6e6'] * len(row)
                else:
                    return ['background-color: #e6ffe6'] * len(row)
            
            styled_feed = df_feed.style.apply(highlight_severity, axis=1)
            st.dataframe(styled_feed, use_container_width=True, hide_index=True)
        
        # Auto-refresh mechanism
        time.sleep(1)
        st.rerun()
    
    else:
        # Static display
        df_feed = generate_mock_feed()
        st.subheader("🚨 Trending Suspicious Posts")
        st.markdown(f"*Last updated: {datetime.now().strftime('%H:%M:%S')}*")
        
        # Color code the dataframe
        def highlight_severity(row):
            if row['Severity'] == 'HIGH':
                return ['background-color: #ffe6e6'] * len(row)
            else:
                return ['background-color: #e6ffe6'] * len(row)
        
        styled_feed = df_feed.style.apply(highlight_severity, axis=1)
        st.dataframe(styled_feed, use_container_width=True, hide_index=True)
        
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    
    # Statistics
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        high_risk_feed = len(df_feed[df_feed['Severity'] == 'HIGH'])
        st.metric("🚨 High Risk Posts", high_risk_feed)
    
    with col2:
        avg_score_feed = df_feed['Risk Score'].mean()
        st.metric("📊 Average Risk Score", f"{avg_score_feed:.1f}")
    
    with col3:
        most_active = df_feed['Platform'].mode()[0]
        st.metric("📱 Most Active Platform", most_active)

# Enhanced footer with animation
st.markdown("""
<div class="footer">
    <div style="display: flex; align-items: center; justify-content: center; gap: 20px;">
        <span>🛡️ <strong>FinGuard v1.0</strong></span>
        <span>|</span>
        <span>Built for <strong>SEBI Safe Space Hackathon</strong></span>
        <span>|</span>
        <span>Protecting Investors from Securities Fraud</span>
        <span>|</span>
        <span style="animation: pulse 2s infinite;">🚀 <strong>Demo Ready</strong></span>
    </div>
</div>

<script>
document.addEventListener('DOMContentLoaded', function() {
    // Add some interactivity for demo
    const metrics = document.querySelectorAll('[data-testid="metric-container"]');
    metrics.forEach(metric => {
        metric.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.transition = 'transform 0.3s ease';
        });
        metric.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
});
</script>
""", unsafe_allow_html=True)