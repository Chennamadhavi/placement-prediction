# Google Form Design - Placement Prediction Survey

## Form Title
**"Student Placement Prediction and Career Guidance Survey"**

## Form Description
This form collects comprehensive data about students to predict their placement potential and provide personalized career guidance.

---

## Questions and Format

### **Section 1: Personal Information**

1. **Email Address** (Email)
   - Required: Yes
   - Help text: "For future communication purposes"

2. **Full Name** (Short Answer)
   - Required: Yes

3. **Roll Number** (Short Answer)
   - Required: Yes

---

### **Section 2: Academic Performance**

4. **10th Grade Percentage** (Number)
   - Required: Yes
   - Range: 0-100
   - Help text: "Enter percentage (0-100)"

5. **12th Grade Percentage** (Number)
   - Required: Yes
   - Range: 0-100

6. **Bachelor's CGPA (Current)** (Number)
   - Required: Yes
   - Range: 0-10
   - Help text: "Enter CGPA on scale of 10"

7. **Bachelors Stream/Branch** (Multiple Choice)
   - Required: Yes
   - Options:
     - Computer Science and Engineering
     - Information Technology
     - Electronics and Communication
     - Electrical Engineering
     - Mechanical Engineering
     - Civil Engineering
     - Other

8. **Bachelors Degree (Expected)** (Dropdown)
   - Required: Yes
   - Options:
     - B.Tech
     - B.E.
     - B.Sc

---

### **Section 3: Work Experience & Internships**

9. **Have you done any internship?** (Multiple Choice)
   - Required: Yes
   - Options:
     - Yes, 1 internship
     - Yes, 2 internships
     - Yes, 3 or more internships
     - No internship

10. **Number of Projects Completed** (Number)
    - Required: Yes
    - Range: 0-20
    - Help text: "Include academic and personal projects"

11. **Work Experience (in months)** (Number)
    - Required: Yes
    - Range: 0-60
    - Help text: "If any, enter duration in months (0 if none)"

---

### **Section 4: Skills Assessment**

12. **Programming Proficiency** (Multiple Choice)
    - Required: Yes
    - Options:
      - Beginner
      - Intermediate
      - Advanced
      - Expert

13. **Domain Knowledge** (Checkboxes - Select all that apply)
    - Required: Yes
    - Options:
      - Web Development
      - Data Science
      - Mobile Development
      - Cloud Computing
      - AI/Machine Learning
      - DevOps
      - Cybersecurity
      - Database Management
      - None

14. **Communication Skills** (Multiple Choice - Linear Scale 1-5)
    - Required: Yes
    - Labels: Poor (1) to Excellent (5)

15. **Problem-Solving Ability** (Multiple Choice - Linear Scale 1-5)
    - Required: Yes
    - Labels: Poor (1) to Excellent (5)

---

### **Section 5: Placement Status & Preferences**

16. **Have you received placement offer(s)?** (Multiple Choice)
    - Required: Yes
    - Options:
      - Yes, 1 offer
      - Yes, multiple offers
      - No offer yet
      - Not interested in placement

17. **Preferred Job Profile** (Checkboxes - Select all that apply)
    - Required: Yes
    - Options:
      - Software Developer
      - Data Analyst
      - Data Scientist
      - Systems Engineer
      - DevOps Engineer
      - Cloud Engineer
      - QA Engineer
      - Business Analyst
      - UX/UI Designer
      - No preference yet

18. **Preferred Salary Range (LPA)** (Multiple Choice)
    - Required: Yes
    - Options:
      - Below 4 LPA
      - 4-6 LPA
      - 6-8 LPA
      - 8-10 LPA
      - 10-12 LPA
      - Above 12 LPA

19. **Willing to Relocate?** (Multiple Choice)
    - Required: Yes
    - Options:
      - Yes
      - No
      - Flexible

20. **Extracurricular Activities** (Checkboxes - Select all that apply)
    - Required: Yes
    - Options:
      - Sports
      - Cultural Activities
      - Technical Clubs
      - Leadership Roles
      - Volunteering
      - None

---

### **Section 6: Additional Information**

21. **Are you enrolled in any certification course?** (Multiple Choice)
    - Required: Yes
    - Options:
      - Yes, pursuing
      - Yes, completed
      - No

22. **Have you participated in hackathons/competitions?** (Multiple Choice)
    - Required: Yes
    - Options:
      - Yes, won/finalist
      - Yes, participated
      - No

23. **Any Backlogs in Bachelor's?** (Multiple Choice)
    - Required: Yes
    - Options:
      - No backlogs
      - 1-2 backlogs
      - More than 2 backlogs

---

## Google Form Setup Instructions

1. **Go to Google Forms** (forms.google.com)
2. **Create New Form** with the title above
3. **Add all questions** in the order specified
4. **Configure settings:**
   - Collect email addresses: YES
   - Restrict to one response per user: YES
   - Allow file uploads: NO
   - Shuffle question order: NO
5. **Set form permissions:** Shareable link or restricted to specific domain
6. **Add custom confirmation message:** "Thank you for completing the survey!"
7. **Export responses to Google Sheet** once you start collecting data

---

## Data Mapping

The Google Form responses will be automatically collected in a Google Sheet. You need to download this as CSV and map it to the structure mentioned in `DATASET_STRUCTURE.md`.

## Expected Response Count

For a robust model:
- **Minimum:** 100-150 responses
- **Recommended:** 200-300 responses for better accuracy
- **Target:** Aim for at least 50% placement + 50% non-placement ratio

