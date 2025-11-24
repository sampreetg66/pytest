import pytest
import pandas as pd
import numpy as np
from datetime import datetime
from unittest.mock import patch, MagicMock
from f4 import get_comprehensive_data_from_bigquery


class TestBigQueryReturns10Values:
    """Test suite verifying the function returns exactly 10 values"""
    
    @patch('f4.bigquery.Client')
    def test_returns_exactly_10_values(self, mock_client_class):
        """Test that function returns exactly 10 values with BigQuery mocked"""
        # Create mock DataFrame to return
        mock_df = pd.DataFrame({
            'id': [1, 2, 3],
            'name': ['Alice', 'Bob', 'Charlie'],
            'score': [85.5, 90.0, 78.5]
        })
        
        # Configure BigQuery mock
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery(
            "test-project",
            "test-dataset",
            "test-table"
        )
        
        # CRITICAL ASSERTION: Verify exactly 10 values returned
        assert len(result) == 10
        
        # Verify BigQuery was called
        mock_client_class.assert_called_once()
        mock_client.query.assert_called_once()
        mock_query_job.to_dataframe.assert_called_once()
        
    @patch('f4.bigquery.Client')
    def test_all_10_values_can_be_unpacked(self, mock_client_class):
        """Test that all 10 values can be unpacked correctly"""
        # Setup mock
        mock_df = pd.DataFrame({'col1': [1, 2], 'col2': [3, 4]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call and unpack all 10 values
        (connection_status, total_rows, avg_value, has_data, column_names,
         metadata, main_df, summary_df, query_info, timestamp) = \
            get_comprehensive_data_from_bigquery("proj", "dataset", "table")
        
        # Verify all 10 variables are not None
        assert connection_status is not None
        assert total_rows is not None
        assert avg_value is not None
        assert has_data is not None
        assert column_names is not None
        assert metadata is not None
        assert main_df is not None
        assert summary_df is not None
        assert query_info is not None
        assert timestamp is not None


class TestReturnValueTypes:
    """Test suite verifying each of the 10 return value types"""
    
    @patch('f4.bigquery.Client')
    def test_value_1_connection_status_is_string(self, mock_client_class):
        """Test that first return value (connection_status) is a string"""
        # Setup mock
        mock_df = pd.DataFrame({'col': [1, 2, 3]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        connection_status = result[0]
        
        # Verify type
        assert isinstance(connection_status, str)
        assert "Successfully connected" in connection_status
        
    @patch('f4.bigquery.Client')
    def test_value_2_total_rows_is_integer(self, mock_client_class):
        """Test that second return value (total_rows) is an integer"""
        mock_df = pd.DataFrame({'col': [1, 2, 3, 4, 5]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        total_rows = result[1]
        
        assert isinstance(total_rows, int)
        assert total_rows == 5
        
    @patch('f4.bigquery.Client')
    def test_value_3_avg_value_is_float(self, mock_client_class):
        """Test that third return value (avg_value) is a float"""
        mock_df = pd.DataFrame({'score': [10.0, 20.0, 30.0]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        avg_value = result[2]
        
        assert isinstance(avg_value, float)
        assert avg_value == 20.0
        
    @patch('f4.bigquery.Client')
    def test_value_4_has_data_is_boolean(self, mock_client_class):
        """Test that fourth return value (has_data) is a boolean"""
        mock_df = pd.DataFrame({'col': [1, 2]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        has_data = result[3]
        
        assert isinstance(has_data, bool)
        assert has_data is True
        
    @patch('f4.bigquery.Client')
    def test_value_5_column_names_is_list(self, mock_client_class):
        """Test that fifth return value (column_names) is a list"""
        mock_df = pd.DataFrame({'col1': [1], 'col2': [2], 'col3': [3]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        column_names = result[4]
        
        assert isinstance(column_names, list)
        assert column_names == ['col1', 'col2', 'col3']
        
    @patch('f4.bigquery.Client')
    def test_value_6_metadata_is_dict(self, mock_client_class):
        """Test that sixth return value (metadata) is a dictionary"""
        mock_df = pd.DataFrame({'col': [1]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        metadata = result[5]
        
        assert isinstance(metadata, dict)
        assert 'project_id' in metadata
        assert 'dataset_id' in metadata
        assert 'table_id' in metadata
        
    @patch('f4.bigquery.Client')
    def test_value_7_main_dataframe_is_dataframe(self, mock_client_class):
        """Test that seventh return value (main_dataframe) is a DataFrame"""
        mock_df = pd.DataFrame({'id': [1, 2], 'name': ['A', 'B']})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        main_dataframe = result[6]
        
        assert isinstance(main_dataframe, pd.DataFrame)
        assert len(main_dataframe) == 2
        pd.testing.assert_frame_equal(main_dataframe, mock_df)
        
    @patch('f4.bigquery.Client')
    def test_value_8_summary_dataframe_is_dataframe(self, mock_client_class):
        """Test that eighth return value (summary_dataframe) is a DataFrame"""
        mock_df = pd.DataFrame({'score': [10, 20, 30]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        summary_dataframe = result[7]
        
        assert isinstance(summary_dataframe, pd.DataFrame)
        
    @patch('f4.bigquery.Client')
    def test_value_9_query_info_is_string(self, mock_client_class):
        """Test that ninth return value (query_info) is a string"""
        mock_df = pd.DataFrame({'col': [1]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        query_info = result[8]
        
        assert isinstance(query_info, str)
        assert "Query executed successfully" in query_info
        
    @patch('f4.bigquery.Client')
    def test_value_10_timestamp_is_datetime(self, mock_client_class):
        """Test that tenth return value (timestamp) is a datetime"""
        mock_df = pd.DataFrame({'col': [1]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        timestamp = result[9]
        
        assert isinstance(timestamp, datetime)


class TestBigQueryMocking:
    """Test suite demonstrating BigQuery mocking"""
    
    @patch('f4.bigquery.Client')
    def test_bigquery_client_is_mocked(self, mock_client_class):
        """Test that BigQuery Client is properly mocked"""
        # Setup mock
        mock_df = pd.DataFrame({'col': [1, 2, 3]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        
        # Verify BigQuery Client was called (mocked, not real!)
        mock_client_class.assert_called_once_with(project="proj")
        
        # Verify query was called
        mock_client.query.assert_called_once()
        call_args = mock_client.query.call_args[0][0]
        assert "SELECT *" in call_args
        assert "proj.ds.table" in call_args
        
        # Verify to_dataframe was called
        mock_query_job.to_dataframe.assert_called_once()
        
    @patch('f4.bigquery.Client')
    def test_with_credentials_path(self, mock_client_class):
        """Test BigQuery connection with credentials path"""
        mock_df = pd.DataFrame({'col': [1]})
        mock_credentials = MagicMock()
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        
        # Mock from_service_account_json
        mock_client_class.from_service_account_json.return_value = mock_client
        
        # Call with credentials
        result = get_comprehensive_data_from_bigquery(
            "proj", "ds", "table",
            credentials_path="/path/to/creds.json"
        )
        
        # Verify credentials method was called
        mock_client_class.from_service_account_json.assert_called_once()
        
    @patch('f4.bigquery.Client')
    def test_with_limit_parameter(self, mock_client_class):
        """Test that LIMIT clause is added to query"""
        mock_df = pd.DataFrame({'col': [1, 2]})
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = mock_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call with limit
        result = get_comprehensive_data_from_bigquery(
            "proj", "ds", "table",
            limit=50
        )
        
        # Verify LIMIT was added to query
        call_args = mock_client.query.call_args[0][0]
        assert "LIMIT 50" in call_args
        
    @patch('f4.bigquery.Client')
    def test_error_handling(self, mock_client_class):
        """Test error handling when BigQuery fails"""
        # Configure mock to raise exception
        mock_client = MagicMock()
        mock_client.query.side_effect = Exception("BigQuery connection failed")
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        
        # Should still return 10 values (error values)
        assert len(result) == 10
        
        # First value should contain error message
        connection_status = result[0]
        assert "Error" in connection_status
        
        # Should have empty/default values
        total_rows = result[1]
        has_data = result[3]
        main_df = result[6]
        
        assert total_rows == 0
        assert has_data is False
        assert len(main_df) == 0


class TestDataFrameContent:
    """Test suite for DataFrame content validation"""
    
    @patch('f4.bigquery.Client')
    def test_main_dataframe_contains_query_results(self, mock_client_class):
        """Test that main DataFrame contains the mocked query results"""
        # Create specific mock data
        expected_df = pd.DataFrame({
            'student_id': ['STU001', 'STU002', 'STU003'],
            'name': ['Alice', 'Bob', 'Charlie'],
            'score': [85.5, 90.0, 78.5]
        })
        
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = expected_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        main_df = result[6]
        
        # Verify DataFrame matches expected
        pd.testing.assert_frame_equal(main_df, expected_df)
        
    @patch('f4.bigquery.Client')
    def test_empty_dataframe_handling(self, mock_client_class):
        """Test handling of empty DataFrame from BigQuery"""
        # Mock empty DataFrame
        empty_df = pd.DataFrame()
        
        mock_client = MagicMock()
        mock_query_job = MagicMock()
        mock_query_job.to_dataframe.return_value = empty_df
        mock_client.query.return_value = mock_query_job
        mock_client_class.return_value = mock_client
        
        # Call function
        result = get_comprehensive_data_from_bigquery("proj", "ds", "table")
        
        total_rows = result[1]
        has_data = result[3]
        column_names = result[4]
        
        assert total_rows == 0
        assert has_data is False
        assert column_names == []


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, '-v', '--tb=short'])
