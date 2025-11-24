import pandas as pd
import numpy as np

def prepare_student_dataframe():
    """
    Prepares and returns a DataFrame with student information.
    
    Returns:
        pd.DataFrame: DataFrame containing student records with columns:
                     student_id, name, marks, average, class, section, roll_number
    """
    np.random.seed(42)  # For reproducibility
    
    # Generate 50 student records
    num_students = 50
    
    # Student IDs (e.g., STU001, STU002, ...)
    student_ids = [f"STU{str(i+1).zfill(3)}" for i in range(num_students)]
    
    # Sample first and last names
    first_names = ['Aarav', 'Vivaan', 'Aditya', 'Arjun', 'Sai', 'Arnav', 'Ayaan', 'Krishna', 
                   'Ishaan', 'Reyansh', 'Aadhya', 'Ananya', 'Diya', 'Isha', 'Kavya', 
                   'Kiara', 'Navya', 'Priya', 'Sara', 'Zara', 'Rohan', 'Aryan', 'Karan',
                   'Rahul', 'Amit', 'Neha', 'Pooja', 'Riya', 'Shreya', 'Tanvi']
    
    last_names = ['Sharma', 'Verma', 'Patel', 'Kumar', 'Singh', 'Gupta', 'Reddy', 'Rao',
                  'Nair', 'Iyer', 'Joshi', 'Mehta', 'Desai', 'Kulkarni', 'Agarwal',
                  'Bansal', 'Malhotra', 'Chopra', 'Kapoor', 'Saxena']
    
    # Generate random names
    names = [f"{np.random.choice(first_names)} {np.random.choice(last_names)}" 
             for _ in range(num_students)]
    
    # Generate marks for 5 subjects (0-100)
    subjects = 5
    all_marks = np.random.randint(40, 100, size=(num_students, subjects))
    
    # Calculate average marks
    averages = np.round(all_marks.mean(axis=1), 2)
    
    # Convert marks array to list of lists for the marks column
    marks_list = all_marks.tolist()
    
    # Classes (9th, 10th, 11th, 12th)
    classes = np.random.choice(['9th', '10th', '11th', '12th'], size=num_students)
    
    # Sections (A, B, C, D)
    sections = np.random.choice(['A', 'B', 'C', 'D'], size=num_students)
    
    # Roll numbers (1-50, distributed across sections)
    roll_numbers = [np.random.randint(1, 51) for _ in range(num_students)]
    
    # Create DataFrame
    df = pd.DataFrame({
        'student_id': student_ids,
        'name': names,
        'marks': marks_list,
        'average': averages,
        'class': classes,
        'section': sections,
        'roll_number': roll_numbers
    })
    
    return df


# Example usage
if __name__ == "__main__":
    student_df = prepare_student_dataframe()
    print("Student DataFrame:")
    print(student_df.head(10))
    print(f"\nTotal records: {len(student_df)}")
    print(f"\nDataFrame Info:")
    print(student_df.info())
    print(f"\nSample statistics:")
    print(student_df['average'].describe())
