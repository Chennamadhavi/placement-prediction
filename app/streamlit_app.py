"""
Streamlit Web Application
AI-Based Placement Prediction and Career Guidance System
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import warnings
from pathlib import Path
import sys

warnings.filterwarnings('ignore')

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from preprocessing import DataPreprocessor
from model_trainer import ModelTrainer
from career_advisor import CareerAdvisor

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Placement Prediction System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS


st.markdown("""
<style>
.main {
    padding: 2rem;
}

.stMetric {
    background-color: #ffffff;
    color: black !important;
    padding: 1rem;
    border-radius: 0.5rem;
}

.stMetric * {
    color: black !important;
}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 📍 Navigation")

page = st.sidebar.radio(
    "Choose a section:",
    [
        "🏠 Home",
        "📊 Data Analysis",
        "🤖 Model Training",
        "🔮 Prediction",
        "📈 Model Evaluation",
        "ℹ️ About"
    ]
)

# ============================================================================
# HOME PAGE
# ============================================================================

if page == "🏠 Home":
    st.markdown("<div class='header-title'>🎓 AI-Based Placement Prediction System</div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Project Type", value="Machine Learning")
    with col2:
        st.metric(label="Algorithms", value="3 Models")
    with col3:
        st.metric(label="Features", value="27+")
    
    st.markdown("""
    ### 📌 Welcome!
    
    This system predicts student placement probability and provides personalized career guidance
    using machine learning algorithms.
    
    ### ✨ Key Features:
    
    1. **Data Preprocessing**: Automatic data cleaning and feature engineering
    2. **Multiple ML Models**: 
       - Logistic Regression
       - Decision Tree Classifier
       - Random Forest Classifier
    3. **Model Evaluation**: Comprehensive metrics (Accuracy, Precision, Recall, F1-Score)
    4. **Individual Predictions**: Predict placement for new students
    5. **Career Guidance**: Personalized career recommendations
    6. **Data Visualization**: Interactive charts and analysis
    
    ### 🚀 Getting Started:
    
    1. **Upload Data**: Go to "Data Analysis" to upload your CSV file
    2. **Train Models**: Use "Model Training" to train the ML models
    3. **Make Predictions**: Navigate to "Prediction" to predict for new students
    4. **View Results**: Check "Model Evaluation" for detailed metrics
    
    ### 📊 Dataset Structure:
    
    The system expects a CSV file with 27 features including:
    - Academic performance (CGPA, 10th, 12th percentage)
    - Experience (internships, projects, work months)
    - Skills (programming, web dev, data science, etc.)
    - Soft skills (communication, problem-solving)
    - Target variable: Placement status (0/1)
    
    ---
    """)
    
    # Load sample data info
    if Path('data/placement_data.csv').exists():
        st.success("✓ Sample dataset found in `data/placement_data.csv`")
        df = pd.read_csv('data/placement_data.csv')
        st.write(f"**Sample Data**: {df.shape[0]} records, {df.shape[1]} features")
    else:
        st.warning("⚠️ No data file found. Place your CSV in `data/` directory.")

# ============================================================================
# DATA ANALYSIS PAGE
# ============================================================================

elif page == "📊 Data Analysis":
    st.markdown("<div class='section-title'>📊 Data Analysis & Preprocessing</div>", unsafe_allow_html=True)
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload your CSV file (or use sample data)",
        type=['csv'],
        help="Your dataset should have 27 features with 'placed' as target column"
    )
    
    if uploaded_file is not None:
        # Save uploaded file
        data_path = 'data/placement_data.csv'
        with open(data_path, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        st.success(f"✓ File uploaded successfully!")
    elif Path('data/placement_data.csv').exists():
        st.info("ℹ️ Using sample data from `data/placement_data.csv`")
        data_path = 'data/placement_data.csv'
    else:
        st.warning("⚠️ Please upload a CSV file or place one in the `data/` directory")
        st.stop()
    
    # Load and display data
    df = pd.read_csv(data_path)
    
    # Create tabs for different analyses
    tab1, tab2, tab3, tab4 = st.tabs(["Data Overview", "Statistics", "Distribution", "Preprocessing"])
    
    with tab1:
        st.subheader("Dataset Overview")
        st.write(f"**Shape**: {df.shape[0]} rows × {df.shape[1]} columns")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Records", df.shape[0])
        with col2:
            st.metric("Total Features", df.shape[1])
        with col3:
            placement_rate = (df['placed'].sum() / len(df) * 100) if 'placed' in df.columns else 0
            st.metric("Placement Rate", f"{placement_rate:.1f}%")
        
        st.subheader("First 10 Rows")
        st.dataframe(df.head(10), use_container_width=True)
        
        st.subheader("Data Types")
        st.dataframe(df.dtypes.astype(str), use_container_width=True)
    
    with tab2:
        st.subheader("Descriptive Statistics")
        st.dataframe(df.describe(), use_container_width=True)
        
        st.subheader("Missing Values")
        missing_df = pd.DataFrame({
            'Column': df.columns,
            'Missing': df.isnull().sum(),
            'Percentage': (df.isnull().sum() / len(df) * 100).round(2)
        })
        st.dataframe(missing_df, use_container_width=True)
    
    with tab3:
        if 'placed' in df.columns:
            st.subheader("Placement Distribution")
            placement_counts = df['placed'].value_counts()
            col1, col2 = st.columns(2)
            
            with col1:
                st.bar_chart(placement_counts)
            
            with col2:
                st.metric("Placed", placement_counts.get(1, 0))
                st.metric("Not Placed", placement_counts.get(0, 0))
        
        # Numeric columns distribution
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            st.subheader("Numeric Features Distribution")
            selected_col = st.selectbox("Select a feature to visualize", numeric_cols)
            st.bar_chart(df[selected_col].value_counts().sort_index())
    
    with tab4:
        st.subheader("Data Preprocessing")
        
        if st.button("Run Preprocessing Pipeline", key="preprocess_btn"):
            with st.spinner("Processing data..."):
                try:
                    preprocessor = DataPreprocessor(data_path)
                    X_train, X_test, y_train, y_test = preprocessor.run_full_pipeline()
                    
                    # Save processed data
                    processed_df = preprocessor.df.copy()
                    processed_df.to_csv('data/processed_data.csv', index=False)
                    
                    # Save preprocessor for later use
                    with open('models/preprocessor.pkl', 'wb') as f:
                        pickle.dump(preprocessor, f)
                    
                    st.success("✓ Preprocessing completed successfully!")
                    
                    st.info(f"""
                    **Preprocessing Summary:**
                    - Training set: {X_train.shape[0]} samples × {X_train.shape[1]} features
                    - Test set: {X_test.shape[0]} samples × {X_test.shape[1]} features
                    - Features scaled: Yes
                    - Categorical encoded: Yes
                    - Outliers handled: Yes
                    """)
                    
                    st.success("Processed data saved to `data/processed_data.csv`")
                    
                except Exception as e:
                    st.error(f"✗ Error during preprocessing: {str(e)}")

# ============================================================================
# MODEL TRAINING PAGE
# ============================================================================

elif page == "🤖 Model Training":
    st.markdown("<div class='section-title'>🤖 Train Classification Models</div>", unsafe_allow_html=True)
    
    st.info("""
    This section trains three classification models:
    1. **Logistic Regression** - Linear model with probabilistic output
    2. **Decision Tree** - Tree-based model with interpretable rules
    3. **Random Forest** - Ensemble of decision trees
    """)
    
    # Check if preprocessed data exists
    if not Path('models/preprocessor.pkl').exists():
        st.warning("⚠️ Preprocessed data not found. Please go to 'Data Analysis' and run preprocessing first.")
        st.stop()
    
    # Load preprocessor
    with open('models/preprocessor.pkl', 'rb') as f:
        preprocessor = pickle.load(f)
    
    # Get processed data
    data_path = 'data/placement_data.csv'
    X_train, X_test, y_train, y_test = preprocessor.run_full_pipeline()
    
    st.subheader("Training Configuration")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Training Samples", X_train.shape[0])
    with col2:
        st.metric("Test Samples", X_test.shape[0])
    with col3:
        st.metric("Features", X_train.shape[1])
    
    # Train models
    if st.button("🚀 Train All Models", key="train_btn"):
        with st.spinner("Training models... This may take a moment..."):
            try:
                trainer = ModelTrainer()
                comparison_df = trainer.train_all_models(X_train, y_train, X_test, y_test)
                
                # Save models
                trainer.save_model('Logistic Regression', 'models/logistic_regression.pkl')
                trainer.save_model('Decision Tree', 'models/decision_tree.pkl')
                trainer.save_model('Random Forest', 'models/random_forest.pkl')
                trainer.save_best_model('models/best_model.pkl')
                
                # Save trainer
                with open('models/trainer.pkl', 'wb') as f:
                    pickle.dump(trainer, f)
                
                st.success("✓ All models trained and saved successfully!")
                
                # Display comparison
                st.subheader("Model Comparison")
                st.dataframe(comparison_df, use_container_width=True)
                
                # Highlight best model
                best_model = comparison_df.loc[comparison_df['Accuracy'].idxmax()]
                st.info(f"**Best Model**: {best_model['Model']} (Accuracy: {best_model['Accuracy']:.4f})")
                
            except Exception as e:
                st.error(f"✗ Error during training: {str(e)}")
    
    # Feature importance
    st.subheader("Feature Importance")
    
    if Path('models/trainer.pkl').exists():
        with open('models/trainer.pkl', 'rb') as f:
            trainer = pickle.load(f)
        
        feature_names = preprocessor.feature_names
        
        # Decision Tree importance
        col1, col2 = st.columns(2)
        
        with col1:
            if 'Decision Tree' in trainer.models:
                st.write("**Decision Tree - Top Features**")
                dt_imp = trainer.models['Decision Tree'].feature_importances_
                dt_imp_df = pd.DataFrame({
                    'Feature': feature_names,
                    'Importance': dt_imp
                }).sort_values('Importance', ascending=False).head(10)
                st.bar_chart(dt_imp_df.set_index('Feature'))
        
        with col2:
            if 'Random Forest' in trainer.models:
                st.write("**Random Forest - Top Features**")
                rf_imp = trainer.models['Random Forest'].feature_importances_
                rf_imp_df = pd.DataFrame({
                    'Feature': feature_names,
                    'Importance': rf_imp
                }).sort_values('Importance', ascending=False).head(10)
                st.bar_chart(rf_imp_df.set_index('Feature'))

# ============================================================================
# PREDICTION PAGE
# ============================================================================

elif page == "🔮 Prediction":
    st.markdown("<div class='section-title'>🔮 Placement Prediction</div>", unsafe_allow_html=True)
    
    # Check if models exist
    if not Path('models/best_model.pkl').exists():
        st.warning("⚠️ Models not trained yet. Please go to 'Model Training' first.")
        st.stop()
    
    # Load models and preprocessor
    with open('models/best_model.pkl', 'rb') as f:
        best_model = pickle.load(f)
    
    with open('models/preprocessor.pkl', 'rb') as f:
        preprocessor = pickle.load(f)
    
    st.subheader("Enter Student Information")
    
    # Create input form
    col1, col2, col3 = st.columns(3)
    
    with col1:
        tenth_percentage = st.number_input("10th Grade %", 0.0, 100.0, 75.0)
        twelfth_percentage = st.number_input("12th Grade %", 0.0, 100.0, 75.0)
        cgpa = st.number_input("Bachelor's CGPA", 0.0, 10.0, 7.5)
    
    with col2:
        num_internships = st.selectbox("Number of Internships", [0, 1, 2, 3])
        num_projects = st.number_input("Number of Projects", 0, 20, 3)
        work_months = st.number_input("Work Experience (months)", 0, 60, 0)
    
    with col3:
        prog_level = st.selectbox(
            "Programming Level",
            ["Beginner", "Intermediate", "Advanced", "Expert"]
        )
        communication = st.slider("Communication Skills", 1, 5, 3)
        problem_solving = st.slider("Problem-Solving", 1, 5, 3)
    
    # Skills checkboxes
    st.subheader("Technical Skills")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        web_dev = st.checkbox("Web Development")
    with col2:
        data_sci = st.checkbox("Data Science")
    with col3:
        cloud = st.checkbox("Cloud Computing")
    with col4:
        ai_ml = st.checkbox("AI/ML")
    with col5:
        cybersec = st.checkbox("Cybersecurity")
    
    # Additional info
    col1, col2, col3 = st.columns(3)
    
    with col1:
        certification = st.selectbox(
            "Certification Status",
            ["None", "Pursuing", "Completed"]
        )
    
    with col2:
        hackathon = st.selectbox(
            "Hackathon Participation",
            ["None", "Participated", "Won"]
        )
    
    with col3:
        backlogs = st.selectbox("Number of Backlogs", [0, 1, 2, 3])
    
    # Predict button
    if st.button("🔮 Predict Placement", key="predict_btn"):
        try:
            # Create student data dictionary
            student_data = {
                'tenth_percentage': tenth_percentage,
                'twelfth_percentage': twelfth_percentage,
                'cgpa': cgpa,
                'num_internships': num_internships,
                'num_projects': num_projects,
                'work_experience_months': work_months,
                'programming_proficiency': prog_level,
                'web_development_skill': 1 if web_dev else 0,
                'data_science_skill': 1 if data_sci else 0,
                'cloud_computing_skill': 1 if cloud else 0,
                'ai_ml_skill': 1 if ai_ml else 0,
                'communication_skills': communication,
                'problem_solving_ability': problem_solving,
                'certification_status': certification,
                'hackathon_participation': hackathon,
                'num_backlogs': backlogs,
                'technical_club_member': 1 if web_dev or data_sci else 0
            }
            
            # Create dataframe for prediction
            pred_df = pd.DataFrame([student_data])
            
            # Preprocess
            processed_data = preprocessor.preprocess_new_data(pred_df)
            
            # Make prediction
            prediction = best_model.predict(processed_data)[0]
            prediction_prob = best_model.predict_proba(processed_data)[0]
            
            # Display results
            st.markdown("---")
            st.markdown("### 📊 Prediction Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                status = "✅ PLACED" if prediction == 1 else "⚠️ NOT PLACED"
                st.metric("Prediction", status)
            
            with col2:
                placed_prob = prediction_prob[1] if len(prediction_prob) > 1 else (1 - prediction_prob[0])
                st.metric("Placement Probability", f"{placed_prob*100:.1f}%")
            
            with col3:
                advisor = CareerAdvisor()
                profile_score = advisor.get_student_profile_score(student_data)
                st.metric("Profile Score", f"{profile_score:.1f}/100")
            
            # Get guidance
            guidance = CareerAdvisor.generate_placement_guidance(
                student_data, prediction, prediction_prob[1]
            )
            
            # Display message
            st.info(f"💬 {guidance['message']}")
            
            # Show career recommendations
            st.markdown("### 🎯 Top Career Recommendations")
            
            for career in guidance['careers'][:3]:
                with st.expander(f"{career['rank']}. {career['career']} ({career['match_percentage']:.0f}% match)"):
                    st.write(f"**Description**: {career['description']}")
                    st.write(f"**Salary Range**: {career['salary_range']}")
                    st.write(f"**Top Companies**: {career['companies']}")
                    st.write(f"**Upskilling Areas**: {', '.join(career['upskilling'][:3])}")
            
            # Show improvements
            st.markdown("### 📈 Areas for Improvement")
            
            improvements = guidance['improvements']
            if improvements['priority_actions']:
                st.write("**Priority Actions:**")
                for action in improvements['priority_actions']:
                    st.write(f"• {action}")
            
        except Exception as e:
            st.error(f"✗ Error during prediction: {str(e)}")

# ============================================================================
# MODEL EVALUATION PAGE
# ============================================================================

elif page == "📈 Model Evaluation":
    st.markdown("<div class='section-title'>📈 Model Evaluation & Metrics</div>", unsafe_allow_html=True)
    
    if not Path('models/trainer.pkl').exists():
        st.warning("⚠️ Models not trained yet. Please go to 'Model Training' first.")
        st.stop()
    
    # Load trainer
    with open('models/trainer.pkl', 'rb') as f:
        trainer = pickle.load(f)
    
    if not trainer.results:
        st.warning("⚠️ No evaluation results found.")
        st.stop()
    
    # Model comparison
    st.subheader("Model Performance Comparison")
    
    comparison_data = {
        'Model': [],
        'Accuracy': [],
        'Precision': [],
        'Recall': [],
        'F1-Score': [],
        'Specificity': []
    }
    
    for model_name, results in trainer.results.items():
        comparison_data['Model'].append(model_name)
        comparison_data['Accuracy'].append(results['accuracy'])
        comparison_data['Precision'].append(results['precision'])
        comparison_data['Recall'].append(results['recall'])
        comparison_data['F1-Score'].append(results['f1_score'])
        comparison_data['Specificity'].append(results['specificity'])
    
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True)
    
    # Visualize metrics
    st.subheader("Metrics Visualization")
    
    metrics_for_chart = comparison_df.set_index('Model')[['Accuracy', 'Precision', 'Recall', 'F1-Score']]
    st.bar_chart(metrics_for_chart)
    
    # Individual model details
    st.subheader("Individual Model Reports")
    
    for model_name, results in trainer.results.items():
        with st.expander(f"📊 {model_name} - Detailed Report"):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Accuracy", f"{results['accuracy']:.4f}")
            with col2:
                st.metric("Precision", f"{results['precision']:.4f}")
            with col3:
                st.metric("Recall", f"{results['recall']:.4f}")
            with col4:
                st.metric("F1-Score", f"{results['f1_score']:.4f}")
            
            # Confusion Matrix
            cm = results['confusion_matrix']
            st.write("**Confusion Matrix:**")
            
            cm_df = pd.DataFrame(
                cm,
                columns=['Predicted Not Placed', 'Predicted Placed'],
                index=['Actual Not Placed', 'Actual Placed']
            )
            st.dataframe(cm_df, use_container_width=True)
            
            # Calculate rates
            tn, fp, fn, tp = cm.ravel()
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("True Positives", tp)
            with col2:
                st.metric("True Negatives", tn)
            with col3:
                st.metric("False Positives", fp)
            with col4:
                st.metric("False Negatives", fn)

# ============================================================================
# ABOUT PAGE
# ============================================================================

elif page == "ℹ️ About":
    st.markdown("<div class='section-title'>ℹ️ About This Project</div>", unsafe_allow_html=True)
    
    st.markdown("""
    ## 🎓 AI-Based Placement Prediction and Career Guidance System
    
    ### 📖 Project Overview
    
    This project is a comprehensive machine learning system designed to predict student placement 
    potential and provide personalized career guidance. It uses data collected through a custom 
    Google Form and trains multiple classification models to make accurate predictions.
    
    ### 🎯 Objectives
    
    1. **Placement Prediction**: Accurately predict which students are likely to be placed
    2. **Career Guidance**: Recommend suitable career paths based on student profiles
    3. **Performance Analysis**: Identify factors that influence placement outcomes
    4. **Student Support**: Provide actionable suggestions for improvement
    
    ### 🧠 Machine Learning Models
    
    #### 1. Logistic Regression
    - **Type**: Linear classification model
    - **Advantages**: Fast, interpretable, provides probability
    - **Use Case**: Quick predictions, baseline model
    
    #### 2. Decision Tree Classifier
    - **Type**: Tree-based classification
    - **Advantages**: Highly interpretable, no scaling needed
    - **Use Case**: Understanding decision rules
    
    #### 3. Random Forest Classifier
    - **Type**: Ensemble learning (100 trees)
    - **Advantages**: High accuracy, robust to outliers
    - **Use Case**: Production predictions
    
    ### 📊 Features (27 Total)
    
    **Academic Performance** (4 features):
    - 10th grade percentage
    - 12th grade percentage
    - Bachelor's CGPA
    - Academic stream/branch
    
    **Experience** (3 features):
    - Number of internships
    - Number of projects
    - Work experience (months)
    
    **Technical Skills** (5 features):
    - Programming proficiency level
    - Web development, Data science, Cloud computing, AI/ML expertise
    
    **Soft Skills** (2 features):
    - Communication skills (1-5 scale)
    - Problem-solving ability (1-5 scale)
    
    **Additional Factors** (5+ features):
    - Certification status
    - Hackathon participation
    - Number of backlogs
    - Extracurricular activities
    
    **Target Variable**:
    - Placement status (1 = Placed, 0 = Not Placed)
    
    ### 🛠️ Technology Stack
    
    - **Python 3.8+**: Programming language
    - **scikit-learn**: Machine learning library
    - **pandas**: Data manipulation
    - **numpy**: Numerical computing
    - **Streamlit**: Web application framework
    - **pickle**: Model serialization
    
    ### 📁 Project Structure
    
    ```
    major_project/
    ├── data/
    │   ├── placement_data.csv          # Raw data
    │   └── processed_data.csv          # Preprocessed data
    ├── models/
    │   ├── logistic_regression.pkl     # LR model
    │   ├── decision_tree.pkl           # DT model
    │   ├── random_forest.pkl           # RF model
    │   ├── best_model.pkl              # Best model
    │   ├── preprocessor.pkl            # Data preprocessor
    │   └── trainer.pkl                 # Model trainer
    ├── src/
    │   ├── preprocessing.py            # Data preprocessing
    │   ├── model_trainer.py            # Model training
    │   └── career_advisor.py           # Career recommendations
    ├── app/
    │   └── streamlit_app.py           # This application
    └── reports/
        ├── project_report.md           # Full report
        └── presentation.md             # PPT content
    ```
    
    ### 🔄 Workflow
    
    1. **Data Collection**: Google Form responses
    2. **Data Preprocessing**: Cleaning, encoding, scaling
    3. **Model Training**: Train 3 classification models
    4. **Model Evaluation**: Compare performance metrics
    5. **Prediction**: Make predictions for new students
    6. **Career Guidance**: Provide recommendations
    
    ### 📈 Expected Outcomes
    
    - Placement prediction accuracy: 75-85%
    - Identification of key placement factors
    - Personalized career path recommendations
    - Data-driven guidance for students
    
    ### 👨‍💼 Use Cases
    
    - **Career Counselors**: Guide students based on predictions
    - **Students**: Understand placement chances and improve
    - **Institutions**: Identify student support areas
    - **Recruiters**: Shortlist potential candidates
    
    ### 📚 References
    
    - scikit-learn documentation: https://scikit-learn.org
    - Streamlit documentation: https://streamlit.io
    - Machine Learning concepts: Andrew Ng's Coursera course
    
    ---
    
    **Created**: 2024 | **Version**: 1.0 | **Status**: Active Development
    """)

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <p style='font-size: 0.9rem; color: #666;'>
            AI-Based Placement Prediction and Career Guidance System | 
            Created for Final Year Major Project
        </p>
    </div>
""", unsafe_allow_html=True)
