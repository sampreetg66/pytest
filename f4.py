from google.cloud import bigquery
import pandas as pd
from datetime import datetime
from typing import Optional


def get_comprehensive_data_from_bigquery(
    project_id: str,
    dataset_id: str,
    table_id: str,
    credentials_path: Optional[str] = None,
    limit: Optional[int] = 100
):
    """
    Connects to BigQuery and returns 10 different values including DataFrames and strings.
    
    Args:
        project_id (str): Google Cloud project ID
        dataset_id (str): BigQuery dataset ID
        table_id (str): BigQuery table ID
        credentials_path (Optional[str]): Path to service account JSON credentials
        limit (Optional[int]): Maximum number of rows to fetch
    
    Returns:
        10 individual values:
        1. connection_status (str): Connection status message
        2. total_rows (int): Total number of rows fetched
        3. avg_value (float): Average of a numeric column
        4. has_data (bool): Whether data was found
        5. column_names (list): List of column names
        6. metadata (dict): Query metadata
        7. main_dataframe (pd.DataFrame): Main query results
        8. summary_dataframe (pd.DataFrame): Summary statistics
        9. query_info (str): Information about the query executed
        10. timestamp (datetime): Timestamp of query execution
    
    Example:
        >>> result = get_comprehensive_data_from_bigquery("my-project", "dataset", "table")
        >>> status, rows, avg, has_data, cols, meta, df, summary, info, ts = result
    """
    try:
        # Initialize BigQuery client
        if credentials_path:
            client = bigquery.Client.from_service_account_json(
                credentials_path,
                project=project_id
            )
        else:
            client = bigquery.Client(project=project_id)
        
        # Build query
        query = f"""
            SELECT *
            FROM `{project_id}.{dataset_id}.{table_id}`
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        # Execute query
        query_job = client.query(query)
        
        # 7. Main DataFrame: Get results as DataFrame
        main_dataframe = query_job.to_dataframe()
        
        # 1. String: Connection status
        connection_status = f"Successfully connected to {project_id}.{dataset_id}.{table_id}"
        
        # 2. Integer: Total rows
        total_rows = len(main_dataframe)
        
        # 3. Float: Average value (from first numeric column if exists)
        numeric_cols = main_dataframe.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            avg_value = float(main_dataframe[numeric_cols[0]].mean())
        else:
            avg_value = 0.0
        
        # 4. Boolean: Has data
        has_data = total_rows > 0
        
        # 5. List: Column names
        column_names = list(main_dataframe.columns)
        
        # 6. Dictionary: Metadata
        metadata = {
            'project_id': project_id,
            'dataset_id': dataset_id,
            'table_id': table_id,
            'row_count': total_rows,
            'column_count': len(column_names),
            'query_executed': query,
            'credentials_used': credentials_path is not None
        }
        
        # 8. Summary DataFrame: Create summary statistics
        if len(numeric_cols) > 0:
            summary_dataframe = main_dataframe[numeric_cols].describe()
        else:
            summary_dataframe = pd.DataFrame({
                'metric': ['total_rows', 'total_columns'],
                'value': [total_rows, len(column_names)]
            })
        
        # 9. String: Query info
        query_info = f"Query executed successfully. Retrieved {total_rows} rows from {table_id}"
        
        # 10. Datetime: Timestamp
        timestamp = datetime.now()
        
        return (
            connection_status,
            total_rows,
            avg_value,
            has_data,
            column_names,
            metadata,
            main_dataframe,
            summary_dataframe,
            query_info,
            timestamp
        )
        
    except Exception as e:
        # Return error values
        error_status = f"Error connecting to BigQuery: {str(e)}"
        return (
            error_status,
            0,
            0.0,
            False,
            [],
            {'error': str(e)},
            pd.DataFrame(),
            pd.DataFrame(),
            f"Query failed: {str(e)}",
            datetime.now()
        )


# Example usage
if __name__ == "__main__":
    # Example (commented out - requires actual BigQuery setup)
    # result = get_comprehensive_data_from_bigquery(
    #     project_id="your-project-id",
    #     dataset_id="your-dataset",
    #     table_id="your-table",
    #     limit=100
    # )
    # 
    # status, rows, avg, has_data, cols, meta, df, summary, info, ts = result
    # print(f"Status: {status}")
    # print(f"Total rows: {rows}")
    # print(f"DataFrame shape: {df.shape}")
    
    print("BigQuery function created successfully!")
    print("Use test_f4.py to test this function with mocked BigQuery client.")
