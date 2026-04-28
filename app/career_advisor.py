"""
Career Suggestion Logic Module
Provides personalized career recommendations based on placement prediction
"""

class CareerAdvisor:
    """
    Provides career guidance based on student profile and placement prediction
    """
    
    # Career profiles based on skills and preferences
    CAREER_PATHS = {
        'Full Stack Developer': {
            'description': 'Build complete web applications from frontend to backend',
            'skills_required': ['Web Development', 'Programming'],
            'salary_range': '6-12 LPA',
            'companies': 'Amazon, Microsoft, Google, TCS, Infosys',
            'upskilling': ['React/Angular', 'Node.js/Django', 'Databases']
        },
        'Data Scientist': {
            'description': 'Analyze complex data and build predictive models',
            'skills_required': ['Data Science', 'AI/ML', 'Programming'],
            'salary_range': '8-15 LPA',
            'companies': 'Amazon, McKinsey, Google, IBM, Flipkart',
            'upskilling': ['Advanced Statistics', 'Deep Learning', 'Big Data']
        },
        'Mobile App Developer': {
            'description': 'Develop native and cross-platform mobile applications',
            'skills_required': ['Mobile Development', 'Programming'],
            'salary_range': '5-10 LPA',
            'companies': 'Amazon, Uber, OLA, Google, Microsoft',
            'upskilling': ['iOS Development', 'Android Development', 'React Native']
        },
        'Cloud Engineer': {
            'description': 'Design and manage cloud infrastructure and services',
            'skills_required': ['Cloud Computing', 'Programming'],
            'salary_range': '7-13 LPA',
            'companies': 'Amazon Web Services, Microsoft Azure, Google Cloud, IBM',
            'upskilling': ['AWS Certification', 'Kubernetes', 'Infrastructure as Code']
        },
        'DevOps Engineer': {
            'description': 'Automate deployment and manage infrastructure',
            'skills_required': ['DevOps', 'Programming', 'Cloud Computing'],
            'salary_range': '8-14 LPA',
            'companies': 'Amazon, Netflix, Google, Microsoft, Adobe',
            'upskilling': ['Docker', 'Kubernetes', 'CI/CD Pipelines', 'Terraform']
        },
        'Cybersecurity Specialist': {
            'description': 'Protect systems and data from security threats',
            'skills_required': ['Cybersecurity', 'Programming'],
            'salary_range': '8-15 LPA',
            'companies': 'Microsoft, Google, Cisco, Qualcomm, Goldman Sachs',
            'upskilling': ['Ethical Hacking', 'Penetration Testing', 'Security Audit']
        },
        'Business Analyst': {
            'description': 'Analyze business requirements and recommend solutions',
            'skills_required': ['Problem-solving', 'Programming'],
            'salary_range': '5-10 LPA',
            'companies': 'TCS, Accenture, Deloitte, EY, PwC',
            'upskilling': ['BPMN', 'Requirements Analysis', 'SQL']
        },
        'QA Engineer': {
            'description': 'Test software and ensure quality standards',
            'skills_required': ['Programming'],
            'salary_range': '4-8 LPA',
            'companies': 'TCS, Wipro, HCL, Infosys, Amazon',
            'upskilling': ['Automation Testing', 'Performance Testing', 'JIRA']
        },
        'Database Administrator': {
            'description': 'Manage and optimize databases',
            'skills_required': ['Database Management', 'Programming'],
            'salary_range': '6-11 LPA',
            'companies': 'Oracle, IBM, Microsoft, TCS, Infosys',
            'upskilling': ['SQL Advanced', 'Database Design', 'Performance Tuning']
        },
        'UI/UX Designer': {
            'description': 'Design intuitive and beautiful user interfaces',
            'skills_required': ['Web Development'],
            'salary_range': '5-10 LPA',
            'companies': 'Google, Microsoft, Adobe, Flipkart, Amazon',
            'upskilling': ['Figma', 'User Research', 'Prototyping']
        }
    }
    
    @staticmethod
    def get_student_profile_score(student_data):
        """
        Calculate overall profile score (0-100)
        
        Args:
            student_data (dict): Student information
        
        Returns:
            float: Profile score
        """
        score = 0
        
        # Academic performance (0-30 points)
        if 'cgpa' in student_data:
            cgpa = float(student_data['cgpa'])
            score += min(30, cgpa * 3)
        
        # Experience (0-20 points)
        if 'num_internships' in student_data:
            num_internships = int(student_data['num_internships'])
            score += min(20, num_internships * 5)
        
        # Skills (0-20 points)
        if 'total_skills' in student_data:
            total_skills = int(student_data['total_skills'])
            score += min(20, total_skills * 2)
        
        # Soft skills (0-20 points)
        if 'communication_skills' in student_data:
            comm = int(student_data['communication_skills'])
            problem = int(student_data.get('problem_solving_ability', 3))
            score += min(20, (comm + problem) * 2)
        
        # Projects and activities (0-10 points)
        if 'num_projects' in student_data:
            num_projects = int(student_data['num_projects'])
            score += min(10, num_projects)
        
        return min(100, score)
    
    @staticmethod
    def recommend_careers(student_data, placement_probability):
        """
        Recommend suitable career paths for the student
        
        Args:
            student_data (dict): Student information
            placement_probability (float): Predicted placement probability (0-1)
        
        Returns:
            dict: Career recommendations
        """
        recommendations = {
            'placement_probability': placement_probability,
            'profile_score': CareerAdvisor.get_student_profile_score(student_data),
            'recommended_careers': [],
            'improvement_areas': [],
            'next_steps': []
        }
        
        # Get student's skills
        preferred_skills = []
        if student_data.get('web_development_skill') == 1:
            preferred_skills.append('Web Development')
        if student_data.get('data_science_skill') == 1:
            preferred_skills.append('Data Science')
        if student_data.get('cloud_computing_skill') == 1:
            preferred_skills.append('Cloud Computing')
        if student_data.get('ai_ml_skill') == 1:
            preferred_skills.append('AI/ML')
        
        # Recommend based on skills
        career_matches = []
        
        for career, details in CareerAdvisor.CAREER_PATHS.items():
            match_score = 0
            required_skills = details['skills_required']
            
            # Calculate skill match
            for skill in required_skills:
                if skill in preferred_skills:
                    match_score += 1
            
            if len(required_skills) > 0:
                match_percentage = (match_score / len(required_skills)) * 100
            else:
                match_percentage = 50
            
            career_matches.append({
                'career': career,
                'match_percentage': match_percentage,
                'details': details
            })
        
        # Sort by match percentage
        career_matches.sort(key=lambda x: x['match_percentage'], reverse=True)
        
        # Recommend top 3-5 careers
        for i, match in enumerate(career_matches[:5]):
            recommendations['recommended_careers'].append({
                'rank': i + 1,
                'career': match['career'],
                'match_percentage': match['match_percentage'],
                'description': match['details']['description'],
                'salary_range': match['details']['salary_range'],
                'companies': match['details']['companies'],
                'upskilling': match['details']['upskilling']
            })
        
        return recommendations
    
    @staticmethod
    def get_improvement_suggestions(student_data):
        """
        Provide suggestions for improvement
        
        Args:
            student_data (dict): Student information
        
        Returns:
            dict: Improvement suggestions
        """
        suggestions = {
            'academic': [],
            'experience': [],
            'skills': [],
            'soft_skills': [],
            'priority_actions': []
        }
        
        # Academic suggestions
        cgpa = float(student_data.get('cgpa', 0))
        if cgpa < 7.0:
            suggestions['academic'].append({
                'area': 'CGPA Improvement',
                'current': f"{cgpa:.2f}",
                'target': '7.5+',
                'action': 'Focus on core subjects and maintain consistent performance'
            })
        
        # Experience suggestions
        num_internships = int(student_data.get('num_internships', 0))
        if num_internships == 0:
            suggestions['experience'].append({
                'area': 'Internship Experience',
                'current': 'None',
                'target': '1-2 internships',
                'action': 'Apply for summer internships in your domain of interest'
            })
            suggestions['priority_actions'].append('Complete at least 1 internship')
        
        # Skills suggestions
        total_skills = int(student_data.get('total_skills', 0))
        if total_skills < 2:
            suggestions['skills'].append({
                'area': 'Technical Skills',
                'current': f'{total_skills} domain skills',
                'target': '3-4 domain skills',
                'action': 'Learn complementary technologies in your field'
            })
            suggestions['priority_actions'].append('Develop 2-3 technical skills')
        
        # Soft skills suggestions
        comm_skills = int(student_data.get('communication_skills', 0))
        problem_skills = int(student_data.get('problem_solving_ability', 0))
        
        if comm_skills < 4:
            suggestions['soft_skills'].append({
                'area': 'Communication',
                'current': f'Level {comm_skills}/5',
                'target': 'Level 4-5',
                'action': 'Participate in presentations and public speaking'
            })
        
        if problem_skills < 4:
            suggestions['soft_skills'].append({
                'area': 'Problem-Solving',
                'current': f'Level {problem_skills}/5',
                'target': 'Level 4-5',
                'action': 'Solve coding problems on platforms like LeetCode'
            })
        
        # Projects suggestion
        num_projects = int(student_data.get('num_projects', 0))
        if num_projects < 3:
            suggestions['priority_actions'].append('Complete 2-3 portfolio projects')
        
        return suggestions
    
    @staticmethod
    def generate_placement_guidance(student_data, placement_prediction, prediction_probability):
        """
        Generate comprehensive placement guidance
        
        Args:
            student_data (dict): Student information
            placement_prediction (int): 1 if predicted placed, 0 if not
            prediction_probability (float): Probability of placement (0-1)
        
        Returns:
            dict: Comprehensive guidance
        """
        guidance = {
            'prediction': 'Likely to be PLACED' if placement_prediction == 1 else 'May FACE CHALLENGES',
            'confidence': f"{prediction_probability * 100:.1f}%",
            'placement_probability': prediction_probability,
            'profile_score': CareerAdvisor.get_student_profile_score(student_data)
        }
        
        # Career recommendations
        career_recs = CareerAdvisor.recommend_careers(student_data, prediction_probability)
        guidance['careers'] = career_recs['recommended_careers']
        
        # Improvement suggestions
        improvements = CareerAdvisor.get_improvement_suggestions(student_data)
        guidance['improvements'] = improvements
        
        # Custom message based on prediction
        if placement_prediction == 1 and prediction_probability > 0.8:
            guidance['message'] = (
                f"Excellent! You have a {prediction_probability*100:.1f}% chance of placement. "
                "Focus on maintaining your performance and tailoring your profile to your target role."
            )
        elif placement_prediction == 1 and prediction_probability > 0.5:
            guidance['message'] = (
                f"Good! You have a {prediction_probability*100:.1f}% chance of placement. "
                "Work on the improvement areas to increase your chances further."
            )
        else:
            guidance['message'] = (
                f"You currently have a {prediction_probability*100:.1f}% chance of placement. "
                "Follow the suggested improvements and focus on building a strong portfolio."
            )
        
        return guidance
    
    @staticmethod
    def get_salary_expectation(student_data, career_preference):
        """
        Get estimated salary expectation
        
        Args:
            student_data (dict): Student information
            career_preference (str): Preferred career path
        
        Returns:
            dict: Salary information
        """
        if career_preference not in CareerAdvisor.CAREER_PATHS:
            return {'error': 'Invalid career preference'}
        
        career_info = CareerAdvisor.CAREER_PATHS[career_preference]
        
        # Adjust based on CGPA
        cgpa = float(student_data.get('cgpa', 7.0))
        salary_multiplier = (cgpa / 10.0) * 1.5 + 0.5  # Range: 0.5 to 2.0
        
        salary_info = {
            'career': career_preference,
            'base_salary_range': career_info['salary_range'],
            'cgpa_factor': salary_multiplier,
            'estimated_salary': f"Can reach ₹{int(10 * salary_multiplier)}-{int(15 * salary_multiplier)} LPA with experience",
            'companies': career_info['companies']
        }
        
        return salary_info


# Usage Example
if __name__ == "__main__":
    # Sample student data
    sample_student = {
        'cgpa': 8.5,
        'num_internships': 2,
        'num_projects': 5,
        'communication_skills': 4,
        'problem_solving_ability': 4,
        'web_development_skill': 1,
        'data_science_skill': 1,
        'cloud_computing_skill': 0,
        'ai_ml_skill': 1,
        'total_skills': 3
    }
    
    # Get recommendations
    advisor = CareerAdvisor()
    placement_prob = 0.85
    
    guidance = advisor.generate_placement_guidance(sample_student, 1, placement_prob)
    
    print("\n" + "="*60)
    print("PLACEMENT GUIDANCE REPORT")
    print("="*60)
    
    print(f"\nPrediction: {guidance['prediction']}")
    print(f"Confidence: {guidance['confidence']}")
    print(f"Profile Score: {guidance['profile_score']:.1f}/100")
    print(f"\nMessage: {guidance['message']}")
    
    print("\n" + "-"*60)
    print("TOP RECOMMENDED CAREERS:")
    print("-"*60)
    
    for career in guidance['careers']:
        print(f"\n{career['rank']}. {career['career']}")
        print(f"   Match: {career['match_percentage']:.1f}%")
        print(f"   Salary: {career['salary_range']}")
        print(f"   Description: {career['description']}")
