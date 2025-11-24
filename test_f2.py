import pytest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock, call
from f2 import (
    get_dataframe_from_bigquery,
    get_student_data_from_bigquery,
    get_filtered_student_data
)


class TestGetDataframeFromBigquery:
    """Test suite for get_dataframe_from_bigquery function using MagicMock"""
    
    @patch('f2.bigquery.Client')
    def test_basic_query_execution(self, mock_client_class):
        """Test basic query execution with MagicMock"""
        # Create mock DataFrame to return
        expected_df = pd.DataFrame({
            'id': [1, 2, 3],
            'name': ['Alice', 'Bob', 'Charlie']
        })
        
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = expected_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Execute function
        query = "SELECT * FROM `project.dataset.table`"
        result_df = get_dataframe_from_bigquery("test-project", query)
        
        # Verify MagicMock was called correctly
        mock_client_class.assert_called_once_with(project="test-project")
        mock_client.query.assert_called_once_with(query)
        mock_query_job.to_dataframe.assert_called_once()
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.bigquery.Client')
    def test_query_with_credentials_path(self, mock_client_class):
        """Test query execution with credentials path using MagicMock"""
        # Create mock DataFrame
        expected_df = pd.DataFrame({'col': [1, 2, 3]})
        
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = expected_df
        mock_client.query.return_value = mock_query_job
        
        # Mock the from_service_account_json method
        mock_credentials = MagicMock()
        mock_client_class.from_service_account_json.return_value = mock_credentials
        mock_client_class.return_value = mock_client
        
        # Execute function
        query = "SELECT * FROM table"
        credentials_path = "/path/to/credentials.json"
        result_df = get_dataframe_from_bigquery(
            "test-project", 
            query, 
            credentials_path=credentials_path
        )
        
        # Verify credentials were used
        mock_client_class.from_service_account_json.assert_called_once_with(credentials_path)
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.bigquery.Client')
    def test_query_execution_error_handling(self, mock_client_class):
        """Test error handling when query fails using MagicMock"""
        # Configure MagicMock to raise exception
        mock_client = MagicMock()
        mock_client.query.side_effect = Exception("Query execution failed")
        mock_client_class.return_value = mock_client
        
        # Verify exception is raised
        with pytest.raises(Exception) as exc_info:
            get_dataframe_from_bigquery("test-project", "SELECT * FROM table")
        
        assert "Error fetching data from BigQuery" in str(exc_info.value)
        assert "Query execution failed" in str(exc_info.value)
        
    @patch('f2.bigquery.Client')
    def test_empty_result_dataframe(self, mock_client_class):
        """Test handling of empty query results using MagicMock"""
        # Create empty DataFrame
        empty_df = pd.DataFrame()
        
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = empty_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Execute function
        result_df = get_dataframe_from_bigquery("test-project", "SELECT * FROM empty_table")
        
        # Verify empty DataFrame is returned
        assert len(result_df) == 0
        assert isinstance(result_df, pd.DataFrame)
        
    @patch('f2.bigquery.Client')
    def test_large_dataframe_result(self, mock_client_class):
        """Test handling of large DataFrame results using MagicMock"""
        # Create large DataFrame
        large_df = pd.DataFrame({
            'id': range(10000),
            'value': np.random.rand(10000)
        })
        
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = large_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Execute function
        result_df = get_dataframe_from_bigquery("test-project", "SELECT * FROM large_table")
        
        # Verify large DataFrame is handled correctly
        assert len(result_df) == 10000
        pd.testing.assert_frame_equal(result_df, large_df)


class TestGetStudentDataFromBigquery:
    """Test suite for get_student_data_from_bigquery function"""
    
    @patch('f2.get_dataframe_from_bigquery')
    def test_basic_student_data_fetch(self, mock_get_df):
        """Test basic student data fetch using MagicMock"""
        # Create mock student DataFrame
        expected_df = pd.DataFrame({
            'student_id': ['STU001', 'STU002'],
            'name': ['Alice', 'Bob'],
            'marks': [[80, 85, 90, 75, 70], [75, 80, 85, 90, 95]],
            'average': [80.0, 85.0],
            'class': ['10th', '10th'],
            'section': ['A', 'B'],
            'roll_number': [1, 2]
        })
        
        # Configure MagicMock
        mock_get_df.return_value = expected_df
        
        # Execute function
        result_df = get_student_data_from_bigquery(
            "test-project",
            "school_data",
            "students"
        )
        
        # Verify the function was called with correct query
        mock_get_df.assert_called_once()
        call_args = mock_get_df.call_args
        
        # Verify query contains correct table reference
        query = call_args[0][1]
        assert "test-project.school_data.students" in query
        assert "student_id" in query
        assert "name" in query
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_student_data_with_limit(self, mock_get_df):
        """Test student data fetch with limit using MagicMock"""
        # Create mock DataFrame
        expected_df = pd.DataFrame({
            'student_id': ['STU001'],
            'name': ['Alice'],
            'average': [80.0]
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function with limit
        result_df = get_student_data_from_bigquery(
            "test-project",
            "school_data",
            "students",
            limit=10
        )
        
        # Verify query includes LIMIT clause
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "LIMIT 10" in query
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_student_data_with_credentials(self, mock_get_df):
        """Test student data fetch with credentials using MagicMock"""
        expected_df = pd.DataFrame({'student_id': ['STU001']})
        mock_get_df.return_value = expected_df
        
        credentials_path = "/path/to/creds.json"
        
        # Execute function
        result_df = get_student_data_from_bigquery(
            "test-project",
            "school_data",
            "students",
            credentials_path=credentials_path
        )
        
        # Verify credentials were passed
        call_args = mock_get_df.call_args
        assert call_args[0][2] == credentials_path
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_student_data_without_limit(self, mock_get_df):
        """Test that query without limit doesn't include LIMIT clause"""
        expected_df = pd.DataFrame({'student_id': ['STU001', 'STU002']})
        mock_get_df.return_value = expected_df
        
        # Execute function without limit
        get_student_data_from_bigquery(
            "test-project",
            "school_data",
            "students",
            limit=None
        )
        
        # Verify query doesn't include LIMIT
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "LIMIT" not in query


class TestGetFilteredStudentData:
    """Test suite for get_filtered_student_data function"""
    
    @patch('f2.get_dataframe_from_bigquery')
    def test_filter_by_minimum_average(self, mock_get_df):
        """Test filtering by minimum average using MagicMock"""
        # Create mock filtered DataFrame
        expected_df = pd.DataFrame({
            'student_id': ['STU001', 'STU002'],
            'name': ['Alice', 'Bob'],
            'average': [85.0, 90.0]
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function with min_average filter
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students",
            min_average=75.0
        )
        
        # Verify query includes average filter
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "average >= 75.0" in query
        assert "ORDER BY average DESC" in query
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_filter_by_class(self, mock_get_df):
        """Test filtering by class using MagicMock"""
        expected_df = pd.DataFrame({
            'student_id': ['STU001'],
            'class': ['10th']
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function with class filter
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students",
            class_filter="10th"
        )
        
        # Verify query includes class filter
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "class = '10th'" in query
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_filter_by_section(self, mock_get_df):
        """Test filtering by section using MagicMock"""
        expected_df = pd.DataFrame({
            'student_id': ['STU001'],
            'section': ['A']
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function with section filter
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students",
            section_filter="A"
        )
        
        # Verify query includes section filter
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "section = 'A'" in query
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_multiple_filters_combined(self, mock_get_df):
        """Test combining multiple filters using MagicMock"""
        expected_df = pd.DataFrame({
            'student_id': ['STU001'],
            'name': ['Alice'],
            'average': [85.0],
            'class': ['10th'],
            'section': ['A']
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function with multiple filters
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students",
            min_average=80.0,
            class_filter="10th",
            section_filter="A"
        )
        
        # Verify query includes all filters
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "average >= 80.0" in query
        assert "class = '10th'" in query
        assert "section = 'A'" in query
        assert "ORDER BY average DESC" in query
        
        # Verify result
        pd.testing.assert_frame_equal(result_df, expected_df)
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_no_filters_applied(self, mock_get_df):
        """Test query with no filters using MagicMock"""
        expected_df = pd.DataFrame({
            'student_id': ['STU001', 'STU002', 'STU003']
        })
        
        mock_get_df.return_value = expected_df
        
        # Execute function without any filters
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students"
        )
        
        # Verify query has WHERE 1=1 but no specific filters
        call_args = mock_get_df.call_args
        query = call_args[0][1]
        assert "WHERE 1=1" in query
        assert "ORDER BY average DESC" in query
        # Should not have specific filter clauses (except the base WHERE)
        assert query.count("AND") == 0  # No additional AND clauses
        
    @patch('f2.get_dataframe_from_bigquery')
    def test_filter_with_credentials(self, mock_get_df):
        """Test filtered query with credentials using MagicMock"""
        expected_df = pd.DataFrame({'student_id': ['STU001']})
        mock_get_df.return_value = expected_df
        
        credentials_path = "/path/to/creds.json"
        
        # Execute function with credentials
        result_df = get_filtered_student_data(
            "test-project",
            "school_data",
            "students",
            min_average=75.0,
            credentials_path=credentials_path
        )
        
        # Verify credentials were passed
        call_args = mock_get_df.call_args
        assert call_args[0][2] == credentials_path


class TestMagicMockFeatures:
    """Test suite demonstrating advanced MagicMock features"""
    
    @patch('f2.bigquery.Client')
    def test_mock_call_count_tracking(self, mock_client_class):
        """Demonstrate MagicMock's call count tracking"""
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = pd.DataFrame({'col': [1]})
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Execute function multiple times
        get_dataframe_from_bigquery("project1", "SELECT 1")
        get_dataframe_from_bigquery("project2", "SELECT 2")
        
        # Verify call counts using MagicMock
        assert mock_client_class.call_count == 2
        assert mock_client.query.call_count == 2
        
    @patch('f2.bigquery.Client')
    def test_mock_call_args_inspection(self, mock_client_class):
        """Demonstrate MagicMock's call_args inspection"""
        # Configure MagicMock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = pd.DataFrame({'col': [1]})
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Execute function
        query = "SELECT * FROM table WHERE id = 1"
        get_dataframe_from_bigquery("test-project", query)
        
        # Inspect call arguments using MagicMock features
        args, kwargs = mock_client.query.call_args
        assert args[0] == query
        
        # Verify using call_args_list
        assert len(mock_client.query.call_args_list) == 1
        assert mock_client.query.call_args_list[0][0][0] == query
        
    @patch('f2.bigquery.Client')
    def test_mock_method_chaining(self, mock_client_class):
        """Demonstrate MagicMock's method chaining"""
        # Configure MagicMock with method chaining
        mock_client = MagicMock()
        
        # Setup chained method calls
        mock_client.query.return_value.to_dataframe.return_value = pd.DataFrame({'id': [1, 2, 3]})
        mock_client_class.return_value = mock_client
        
        # Execute function
        result_df = get_dataframe_from_bigquery("test-project", "SELECT * FROM table")
        
        # Verify method chaining worked
        assert len(result_df) == 3
        mock_client.query.assert_called_once()
        mock_client.query.return_value.to_dataframe.assert_called_once()
        
    @patch('f2.bigquery.Client')
    def test_mock_side_effect_for_multiple_calls(self, mock_client_class):
        """Demonstrate MagicMock's side_effect for different return values"""
        # Configure MagicMock with side_effect
        mock_client = MagicMock()
        mock_query_job1 = MagicMock()
        mock_query_job1.to_dataframe.return_value = pd.DataFrame({'result': [1]})
        mock_query_job2 = MagicMock()
        mock_query_job2.to_dataframe.return_value = pd.DataFrame({'result': [2]})
        
        # Use side_effect to return different values
        mock_client.query.side_effect = [mock_query_job1, mock_query_job2]
        mock_client_class.return_value = mock_client
        
        # Execute function twice
        result1 = get_dataframe_from_bigquery("project", "SELECT 1")
        result2 = get_dataframe_from_bigquery("project", "SELECT 2")
        
        # Verify different results
        assert result1['result'].iloc[0] == 1
        assert result2['result'].iloc[0] == 2


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, '-v', '--tb=short'])
