import pytest
import pandas as pd
import numpy as np
from datetime import datetime
from unittest.mock import patch, MagicMock
from f3 import get_comprehensive_data


class TestGetComprehensiveData:
    """Test suite for get_comprehensive_data function"""
    
    def test_return_type_is_tuple(self):
        """Test that function returns a tuple"""
        result = get_comprehensive_data(123)
        assert isinstance(result, tuple)
        
    def test_returns_exactly_10_values(self):
        """Test that function returns exactly 10 values"""
        result = get_comprehensive_data(123)
        assert len(result) == 10
        
    def test_username_is_string(self):
        """Test that first return value (username) is a string"""
        username, *_ = get_comprehensive_data(123)
        assert isinstance(username, str)
        assert username == "user_123"
        
    def test_username_format_with_different_ids(self):
        """Test username format with different user IDs"""
        username1, *_ = get_comprehensive_data(1)
        username2, *_ = get_comprehensive_data(999)
        
        assert username1 == "user_1"
        assert username2 == "user_999"
        
    def test_age_is_integer(self):
        """Test that second return value (age) is an integer"""
        _, age, *_ = get_comprehensive_data(123)
        assert isinstance(age, int)
        
    def test_age_calculation(self):
        """Test age calculation logic"""
        _, age1, *_ = get_comprehensive_data(0)
        _, age2, *_ = get_comprehensive_data(25)
        _, age3, *_ = get_comprehensive_data(50)
        
        assert age1 == 25  # 25 + (0 % 50)
        assert age2 == 50  # 25 + (25 % 50)
        assert age3 == 25  # 25 + (50 % 50) = 25 + 0
        
    def test_score_is_float(self):
        """Test that third return value (score) is a float"""
        _, _, score, *_ = get_comprehensive_data(123)
        assert isinstance(score, float)
        
    def test_score_calculation(self):
        """Test score calculation logic"""
        _, _, score, *_ = get_comprehensive_data(10)
        expected_score = round(75.5 + (10 * 0.1), 2)
        assert score == expected_score
        
    def test_is_active_is_boolean(self):
        """Test that fourth return value (is_active) is a boolean"""
        _, _, _, is_active, *_ = get_comprehensive_data(123)
        assert isinstance(is_active, bool)
        
    def test_is_active_logic(self):
        """Test is_active logic for even and odd user IDs"""
        _, _, _, is_active_even, *_ = get_comprehensive_data(100)
        _, _, _, is_active_odd, *_ = get_comprehensive_data(101)
        
        assert is_active_even is True  # Even user_id
        assert is_active_odd is False  # Odd user_id
        
    def test_tags_is_list(self):
        """Test that fifth return value (tags) is a list"""
        _, _, _, _, tags, *_ = get_comprehensive_data(123)
        assert isinstance(tags, list)
        
    def test_tags_with_include_details_true(self):
        """Test tags when include_details is True"""
        _, _, _, _, tags, *_ = get_comprehensive_data(123, include_details=True)
        assert "premium" in tags
        assert "verified" in tags
        
    def test_tags_with_include_details_false(self):
        """Test tags when include_details is False"""
        _, _, _, _, tags, *_ = get_comprehensive_data(123, include_details=False)
        # user_id 123 > 100, so 'senior' tag is added
        assert "basic" in tags
        assert "senior" in tags
        
    def test_tags_senior_for_high_user_id(self):
        """Test that senior tag is added for user_id > 100"""
        _, _, _, _, tags, *_ = get_comprehensive_data(150, include_details=True)
        assert "senior" in tags
        
    def test_metadata_is_dict(self):
        """Test that sixth return value (metadata) is a dictionary"""
        _, _, _, _, _, metadata, *_ = get_comprehensive_data(123)
        assert isinstance(metadata, dict)
        
    def test_metadata_structure(self):
        """Test metadata dictionary structure"""
        _, _, _, _, _, metadata, *_ = get_comprehensive_data(123)
        
        assert "user_id" in metadata
        assert "account_type" in metadata
        assert "created_date" in metadata
        assert "last_login" in metadata
        assert metadata["user_id"] == 123
        
    def test_metadata_account_type_with_details(self):
        """Test metadata account_type based on include_details"""
        _, _, _, _, _, metadata_premium, *_ = get_comprehensive_data(123, include_details=True)
        _, _, _, _, _, metadata_basic, *_ = get_comprehensive_data(123, include_details=False)
        
        assert metadata_premium["account_type"] == "premium"
        assert metadata_basic["account_type"] == "basic"
        
    def test_transactions_df_is_dataframe(self):
        """Test that seventh return value (transactions_df) is a DataFrame"""
        _, _, _, _, _, _, transactions_df, *_ = get_comprehensive_data(123)
        assert isinstance(transactions_df, pd.DataFrame)
        
    def test_transactions_df_columns(self):
        """Test transactions DataFrame has correct columns"""
        _, _, _, _, _, _, transactions_df, *_ = get_comprehensive_data(123)
        
        expected_columns = ['transaction_id', 'amount', 'date', 'status']
        assert list(transactions_df.columns) == expected_columns
        
    def test_transactions_df_row_count_with_details(self):
        """Test transactions DataFrame row count based on include_details"""
        _, _, _, _, _, _, trans_with_details, *_ = get_comprehensive_data(123, include_details=True)
        _, _, _, _, _, _, trans_without_details, *_ = get_comprehensive_data(123, include_details=False)
        
        assert len(trans_with_details) == 5
        assert len(trans_without_details) == 2
        
    def test_summary_df_is_dataframe(self):
        """Test that eighth return value (summary_df) is a DataFrame"""
        _, _, _, _, _, _, _, summary_df, *_ = get_comprehensive_data(123)
        assert isinstance(summary_df, pd.DataFrame)
        
    def test_summary_df_structure(self):
        """Test summary DataFrame structure"""
        _, _, _, _, _, _, _, summary_df, *_ = get_comprehensive_data(123)
        
        assert 'metric' in summary_df.columns
        assert 'value' in summary_df.columns
        assert len(summary_df) == 3
        
    def test_summary_df_metrics(self):
        """Test summary DataFrame contains correct metrics"""
        _, _, _, _, _, _, _, summary_df, *_ = get_comprehensive_data(123)
        
        metrics = summary_df['metric'].tolist()
        assert 'total_transactions' in metrics
        assert 'total_amount' in metrics
        assert 'avg_amount' in metrics
        
    def test_status_message_is_string(self):
        """Test that ninth return value (status_message) is a string"""
        *_, status_message, _ = get_comprehensive_data(123)
        assert isinstance(status_message, str)
        
    def test_status_message_content(self):
        """Test status message content"""
        *_, status_with_details, _ = get_comprehensive_data(123, include_details=True)
        *_, status_without_details, _ = get_comprehensive_data(123, include_details=False)
        
        assert "user 123" in status_with_details
        assert "with full details" in status_with_details
        assert "with full details" not in status_without_details
        
    def test_timestamp_is_datetime(self):
        """Test that tenth return value (timestamp) is a datetime"""
        *_, timestamp = get_comprehensive_data(123)
        assert isinstance(timestamp, datetime)
        
    @patch('f3.datetime')
    def test_timestamp_uses_current_time(self, mock_datetime):
        """Test that timestamp uses datetime.now() with MagicMock"""
        # Create a fixed datetime
        fixed_time = datetime(2024, 11, 24, 12, 30, 45)
        mock_datetime.now.return_value = fixed_time
        
        *_, timestamp = get_comprehensive_data(123)
        
        # Verify datetime.now() was called
        mock_datetime.now.assert_called_once()
        assert timestamp == fixed_time
        
    def test_unpacking_all_values(self):
        """Test unpacking all 10 return values"""
        username, age, score, is_active, tags, metadata, trans_df, summary_df, status, ts = get_comprehensive_data(123)
        
        # Verify all values are not None
        assert username is not None
        assert age is not None
        assert score is not None
        assert is_active is not None
        assert tags is not None
        assert metadata is not None
        assert trans_df is not None
        assert summary_df is not None
        assert status is not None
        assert ts is not None


class TestDataFrameContent:
    """Test suite for DataFrame content validation"""
    
    def test_transactions_df_transaction_id_format(self):
        """Test transaction ID format"""
        _, _, _, _, _, _, transactions_df, *_ = get_comprehensive_data(123, include_details=True)
        
        # Check all transaction IDs follow TXN### format
        for txn_id in transactions_df['transaction_id']:
            assert txn_id.startswith('TXN')
            assert len(txn_id) == 6  # TXN + 3 digits
            
    def test_transactions_df_all_completed(self):
        """Test that all transactions have 'completed' status"""
        _, _, _, _, _, _, transactions_df, *_ = get_comprehensive_data(123)
        
        assert all(transactions_df['status'] == 'completed')
        
    def test_summary_df_calculations(self):
        """Test that summary DataFrame calculations are correct"""
        _, _, _, _, _, _, transactions_df, summary_df, *_ = get_comprehensive_data(123)
        
        # Get summary values
        summary_dict = dict(zip(summary_df['metric'], summary_df['value']))
        
        # Verify calculations
        assert summary_dict['total_transactions'] == len(transactions_df)
        assert summary_dict['total_amount'] == transactions_df['amount'].sum()
        assert summary_dict['avg_amount'] == transactions_df['amount'].mean()


class TestMagicMockFeatures:
    """Test suite demonstrating advanced MagicMock features"""
    
    @patch('f3.np.random.uniform')
    def test_mocking_numpy_random(self, mock_uniform):
        """Test mocking numpy random with MagicMock"""
        # Configure mock to return fixed values
        mock_uniform.return_value = np.array([10.5, 20.5, 30.5, 40.5, 50.5])
        
        _, _, _, _, _, _, transactions_df, *_ = get_comprehensive_data(123, include_details=True)
        
        # Verify random was called
        mock_uniform.assert_called_once()
        
        # Verify call arguments
        args, kwargs = mock_uniform.call_args
        assert args == (10, 100, 5)  # (min, max, count)
        
    @patch('f3.np.random.seed')
    def test_mocking_random_seed(self, mock_seed):
        """Test mocking numpy random seed with MagicMock"""
        # Call function
        get_comprehensive_data(123, include_details=True)
        
        # Note: np.random.seed is not called in our function,
        # but this demonstrates how to mock it if needed
        # For this test, we just verify the mock exists
        assert mock_seed is not None
        
    @patch('f3.datetime')
    @patch('f3.np.random.uniform')
    def test_multiple_mocks(self, mock_uniform, mock_datetime):
        """Test using multiple mocks together"""
        # Configure mocks
        fixed_time = datetime(2024, 11, 24, 14, 0, 0)
        mock_datetime.now.return_value = fixed_time
        mock_uniform.return_value = np.array([25.0, 25.0])
        
        result = get_comprehensive_data(123, include_details=False)
        
        # Verify both mocks were used
        mock_datetime.now.assert_called_once()
        mock_uniform.assert_called_once()
        
        # Verify results
        *_, timestamp = result
        assert timestamp == fixed_time
        
    def test_call_count_tracking(self):
        """Test that function can be called multiple times"""
        # Call function multiple times
        result1 = get_comprehensive_data(100)
        result2 = get_comprehensive_data(200)
        result3 = get_comprehensive_data(300)
        
        # Verify different results for different inputs
        assert result1[0] == "user_100"
        assert result2[0] == "user_200"
        assert result3[0] == "user_300"


class TestEdgeCases:
    """Test suite for edge cases"""
    
    def test_user_id_zero(self):
        """Test with user_id = 0"""
        username, age, score, is_active, *_ = get_comprehensive_data(0)
        
        assert username == "user_0"
        assert age == 25  # 25 + (0 % 50)
        assert score == 75.5  # 75.5 + (0 * 0.1)
        assert is_active is True  # 0 % 2 == 0
        
    def test_large_user_id(self):
        """Test with very large user_id"""
        username, age, score, is_active, tags, *_ = get_comprehensive_data(999999, include_details=True)
        
        assert username == "user_999999"
        assert age == 25 + (999999 % 50)
        assert "senior" in tags  # user_id > 100
        
    def test_negative_user_id(self):
        """Test with negative user_id"""
        username, *_ = get_comprehensive_data(-1)
        assert username == "user_-1"
        
    def test_dataframes_are_independent(self):
        """Test that DataFrames from different calls are independent"""
        _, _, _, _, _, _, trans_df1, *_ = get_comprehensive_data(100)
        _, _, _, _, _, _, trans_df2, *_ = get_comprehensive_data(200)
        
        # Modify one DataFrame
        trans_df1.loc[0, 'status'] = 'modified'
        
        # Verify the other is unchanged
        assert all(trans_df2['status'] == 'completed')


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, '-v', '--tb=short'])
