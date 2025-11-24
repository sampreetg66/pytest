import pandas as pd
import numpy as np
from datetime import datetime
from typing import Tuple


def get_comprehensive_data(user_id: int, include_details: bool = True):
    """
    Returns 10 different types of values for comprehensive testing.
    
    Args:
        user_id (int): User ID to fetch data for
        include_details (bool): Whether to include detailed information
    
    Returns:
        Tuple containing:
        1. username (str): User's username
        2. age (int): User's age
        3. score (float): User's score
        4. is_active (bool): Whether user is active
        5. tags (list): List of user tags
        6. metadata (dict): User metadata dictionary
        7. transactions_df (pd.DataFrame): User transactions DataFrame
        8. summary_df (pd.DataFrame): Summary statistics DataFrame
        9. status_message (str): Status message
        10. timestamp (datetime): Current timestamp
    
    Example:
        >>> result = get_comprehensive_data(123)
        >>> username, age, score, is_active, tags, metadata, trans_df, summary_df, status, ts = result
    """
    # 1. String: Username
    username = f"user_{user_id}"
    
    # 2. Integer: Age
    age = 25 + (user_id % 50)  # Age between 25-74
    
    # 3. Float: Score
    score = round(75.5 + (user_id * 0.1), 2)
    
    # 4. Boolean: Active status
    is_active = user_id % 2 == 0
    
    # 5. List: Tags
    tags = ["premium", "verified"] if include_details else ["basic"]
    if user_id > 100:
        tags.append("senior")
    
    # 6. Dictionary: Metadata
    metadata = {
        "user_id": user_id,
        "account_type": "premium" if include_details else "basic",
        "created_date": "2024-01-01",
        "last_login": "2024-11-24"
    }
    
    # 7. DataFrame: Transactions
    num_transactions = 5 if include_details else 2
    transactions_df = pd.DataFrame({
        'transaction_id': [f"TXN{i+1:03d}" for i in range(num_transactions)],
        'amount': np.random.uniform(10, 100, num_transactions).round(2),
        'date': pd.date_range('2024-01-01', periods=num_transactions, freq='D'),
        'status': ['completed'] * num_transactions
    })
    
    # 8. DataFrame: Summary statistics
    summary_df = pd.DataFrame({
        'metric': ['total_transactions', 'total_amount', 'avg_amount'],
        'value': [
            len(transactions_df),
            transactions_df['amount'].sum(),
            transactions_df['amount'].mean()
        ]
    })
    
    # 9. String: Status message
    status_message = f"Data retrieved successfully for user {user_id}"
    if include_details:
        status_message += " with full details"
    
    # 10. Datetime: Timestamp
    timestamp = datetime.now()
    
    return (
        username,
        age,
        score,
        is_active,
        tags,
        metadata,
        transactions_df,
        summary_df,
        status_message,
        timestamp
    )


# Example usage
if __name__ == "__main__":
    # Get comprehensive data
    result = get_comprehensive_data(123, include_details=True)
    
    username, age, score, is_active, tags, metadata, trans_df, summary_df, status, ts = result
    
    print(f"Username: {username}")
    print(f"Age: {age}")
    print(f"Score: {score}")
    print(f"Active: {is_active}")
    print(f"Tags: {tags}")
    print(f"Metadata: {metadata}")
    print(f"\nTransactions DataFrame:")
    print(trans_df)
    print(f"\nSummary DataFrame:")
    print(summary_df)
    print(f"\nStatus: {status}")
    print(f"Timestamp: {ts}")
