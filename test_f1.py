import pytest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock
from f1 import prepare_student_dataframe


class TestPrepareStudentDataframe:
    """Test suite for prepare_student_dataframe function"""
    
    def test_dataframe_structure(self):
        """Test that the DataFrame has the correct structure and columns"""
        df = prepare_student_dataframe()
        
        # Check if result is a DataFrame
        assert isinstance(df, pd.DataFrame)
        
        # Check column names
        expected_columns = ['student_id', 'name', 'marks', 'average', 'class', 'section', 'roll_number']
        assert list(df.columns) == expected_columns
        
    def test_dataframe_row_count(self):
        """Test that the DataFrame contains exactly 50 records"""
        df = prepare_student_dataframe()
        assert len(df) == 50
        
    def test_student_id_format(self):
        """Test that student IDs follow the correct format"""
        df = prepare_student_dataframe()
        
        # Check all student IDs start with 'STU'
        assert all(df['student_id'].str.startswith('STU'))
        
        # Check all student IDs are unique
        assert df['student_id'].nunique() == 50
        
        # Check format (STU001, STU002, etc.)
        assert df['student_id'].iloc[0] == 'STU001'
        assert df['student_id'].iloc[49] == 'STU050'
        
    def test_name_column_not_empty(self):
        """Test that all names are non-empty strings"""
        df = prepare_student_dataframe()
        
        # Check no null values
        assert df['name'].notna().all()
        
        # Check all are strings
        assert all(isinstance(name, str) for name in df['name'])
        
        # Check names have both first and last name (contain space)
        assert all(' ' in name for name in df['name'])
        
    def test_marks_structure(self):
        """Test that marks column contains lists of correct length"""
        df = prepare_student_dataframe()
        
        # Check all marks are lists
        assert all(isinstance(marks, list) for marks in df['marks'])
        
        # Check each list has 5 subjects
        assert all(len(marks) == 5 for marks in df['marks'])
        
        # Check all marks are within valid range (40-100)
        for marks in df['marks']:
            assert all(40 <= mark <= 100 for mark in marks)
            
    def test_average_calculation(self):
        """Test that average is correctly calculated from marks"""
        df = prepare_student_dataframe()
        
        # Verify average calculation for each row
        for idx, row in df.iterrows():
            expected_avg = round(sum(row['marks']) / len(row['marks']), 2)
            assert row['average'] == expected_avg
            
    def test_average_range(self):
        """Test that averages are within expected range"""
        df = prepare_student_dataframe()
        
        # Average should be between 40 and 100
        assert df['average'].min() >= 40
        assert df['average'].max() <= 100
        
    def test_class_values(self):
        """Test that class column contains valid values"""
        df = prepare_student_dataframe()
        
        valid_classes = ['9th', '10th', '11th', '12th']
        assert all(cls in valid_classes for cls in df['class'])
        
    def test_section_values(self):
        """Test that section column contains valid values"""
        df = prepare_student_dataframe()
        
        valid_sections = ['A', 'B', 'C', 'D']
        assert all(section in valid_sections for section in df['section'])
        
    def test_roll_number_range(self):
        """Test that roll numbers are within valid range"""
        df = prepare_student_dataframe()
        
        assert df['roll_number'].min() >= 1
        assert df['roll_number'].max() <= 50
        
    def test_no_null_values(self):
        """Test that there are no null values in the DataFrame"""
        df = prepare_student_dataframe()
        
        assert df.notna().all().all()
        
    @patch('f1.np.random.seed')
    def test_random_seed_called(self, mock_seed):
        """Test that random seed is set for reproducibility"""
        prepare_student_dataframe()
        mock_seed.assert_called_once_with(42)
        
    @patch('f1.np.random.randint')
    def test_marks_generation_mocked(self, mock_randint):
        """Test marks generation with mocked random values"""
        # Mock the marks generation - first call returns marks array, subsequent calls return roll numbers
        mock_marks = np.array([[80, 85, 90, 75, 70]] * 50)
        mock_randint.side_effect = [mock_marks] + list(range(1, 51))
        
        df = prepare_student_dataframe()
        
        # Verify the function was called
        assert mock_randint.called
        # Verify we got the expected number of calls (1 for marks + 50 for roll numbers)
        assert mock_randint.call_count == 51
        
    @patch('f1.np.random.choice')
    def test_class_section_generation_mocked(self, mock_choice):
        """Test class and section generation with mocked random choice"""
        # np.random.choice is called:
        # - twice per student for names (first name + last name) = 100 times
        # - once for all classes (with size=50) = 1 time
        # - once for all sections (with size=50) = 1 time
        # Total = 102 calls
        
        # Return specific values for each call
        mock_values = (
            ['Aarav'] * 50 +      # First names (50 calls, one per student)
            ['Sharma'] * 50 +     # Last names (50 calls, one per student)
            [np.array(['10th'] * 50)] +  # Classes (1 call with size=50)
            [np.array(['A'] * 50)]       # Sections (1 call with size=50)
        )
        mock_choice.side_effect = mock_values
        
        df = prepare_student_dataframe()
        
        # Verify mock was called
        assert mock_choice.called
        # Verify we got the expected number of calls
        assert mock_choice.call_count == 102
        
    def test_dataframe_dtypes(self):
        """Test that DataFrame columns have correct data types"""
        df = prepare_student_dataframe()
        
        # Check data types
        assert df['student_id'].dtype == object
        assert df['name'].dtype == object
        assert df['marks'].dtype == object
        assert df['average'].dtype == float
        assert df['class'].dtype == object
        assert df['section'].dtype == object
        assert df['roll_number'].dtype in [np.int64, np.int32, int]
        
    def test_reproducibility_with_seed(self):
        """Test that the function produces same results with same seed"""
        # Since the function sets seed internally, we should get same results
        df1 = prepare_student_dataframe()
        df2 = prepare_student_dataframe()
        
        # Both DataFrames should be identical
        pd.testing.assert_frame_equal(df1, df2)
        
    def test_with_explicit_magic_mock(self):
        """Test using explicit MagicMock for pandas DataFrame"""
        # Create a real DataFrame first to use as return value
        real_df = prepare_student_dataframe()
        
        with patch('f1.pd.DataFrame') as mock_dataframe:
            # Configure MagicMock to return a real DataFrame
            mock_dataframe.return_value = real_df
            
            # Call the function
            result = prepare_student_dataframe()
            
            # Verify DataFrame constructor was called
            assert mock_dataframe.called
            assert mock_dataframe.call_count == 1
            
            # Verify the constructor was called with a dict argument
            call_args = mock_dataframe.call_args
            assert call_args is not None
            
            # Verify the dict has the expected keys
            if call_args[0]:  # positional args
                data_dict = call_args[0][0]
                expected_keys = ['student_id', 'name', 'marks', 'average', 'class', 'section', 'roll_number']
                assert list(data_dict.keys()) == expected_keys
                # Verify each key has 50 values
                for key in expected_keys:
                    assert len(data_dict[key]) == 50
                
    def test_numpy_seed_with_magic_mock(self):
        """Test that np.random.seed is called with MagicMock verification"""
        with patch('f1.np.random.seed') as mock_seed:
            df = prepare_student_dataframe()
            
            # Verify seed was called using MagicMock's assertion methods
            mock_seed.assert_called_once_with(42)
            
            # Demonstrate MagicMock's call tracking features
            assert mock_seed.called
            assert mock_seed.call_count == 1
            
            # Verify call arguments using call_args
            args, kwargs = mock_seed.call_args
            assert args == (42,)
            assert kwargs == {}
            
            # Verify using call_args_list
            assert len(mock_seed.call_args_list) == 1
            assert mock_seed.call_args_list[0][0] == (42,)
            
    def test_random_choice_call_verification_with_magic_mock(self):
        """Test that np.random.choice is called with correct arguments using MagicMock"""
        with patch('f1.np.random.choice') as mock_choice:
            # Setup MagicMock to return appropriate values
            mock_choice.side_effect = (
                ['Aarav'] * 50 +
                ['Sharma'] * 50 +
                [np.array(['10th'] * 50)] +
                [np.array(['A'] * 50)]
            )
            
            df = prepare_student_dataframe()
            
            # Verify the mock was called correct number of times
            assert mock_choice.call_count == 102
            
            # Verify specific calls using call_args_list
            calls = mock_choice.call_args_list
            
            # First 100 calls should be for names (no size parameter)
            for i in range(100):
                assert 'size' not in calls[i][1]  # kwargs should not have 'size'
            
            # Last 2 calls should have size=50
            assert calls[100][1]['size'] == 50  # classes
            assert calls[101][1]['size'] == 50  # sections
        
    def test_marks_are_integers(self):
        """Test that all marks are integers"""
        df = prepare_student_dataframe()
        
        for marks_list in df['marks']:
            assert all(isinstance(mark, (int, np.integer)) for mark in marks_list)
            
    def test_average_precision(self):
        """Test that average is rounded to 2 decimal places"""
        df = prepare_student_dataframe()
        
        for avg in df['average']:
            # Check that there are at most 2 decimal places
            decimal_places = len(str(avg).split('.')[-1]) if '.' in str(avg) else 0
            assert decimal_places <= 2


# Additional integration tests
class TestDataFrameIntegration:
    """Integration tests for the complete DataFrame"""
    
    def test_dataframe_can_be_saved_to_csv(self, tmp_path):
        """Test that DataFrame can be saved to CSV"""
        df = prepare_student_dataframe()
        csv_path = tmp_path / "students.csv"
        
        # Should not raise any exception
        df.to_csv(csv_path, index=False)
        
        # Verify file was created
        assert csv_path.exists()
        
        # Read back and verify
        df_read = pd.read_csv(csv_path)
        assert len(df_read) == 50
        
    def test_dataframe_filtering(self):
        """Test that DataFrame can be filtered correctly"""
        df = prepare_student_dataframe()
        
        # Filter by class
        class_10_students = df[df['class'] == '10th']
        assert all(class_10_students['class'] == '10th')
        
        # Filter by average > 70
        high_performers = df[df['average'] > 70]
        assert all(high_performers['average'] > 70)
        
    def test_dataframe_groupby_operations(self):
        """Test that DataFrame supports groupby operations"""
        df = prepare_student_dataframe()
        
        # Group by class and calculate mean
        class_avg = df.groupby('class')['average'].mean()
        
        # Should have groups for classes present in data
        assert len(class_avg) > 0
        assert all(isinstance(avg, (float, np.floating)) for avg in class_avg)


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, '-v', '--tb=short'])
