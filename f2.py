from google.cloud import bigquery
import pandas as pd
from typing import Optional


def get_dataframe_from_bigquery(
    project_id: str,
    query: str,
    credentials_path: Optional[str] = None
) -> pd.DataFrame:
    """
    Fetches data from BigQuery and returns it as a pandas DataFrame.
    
    Args:
        project_id (str): Google Cloud project ID
        query (str): SQL query to execute
        credentials_path (Optional[str]): Path to service account JSON credentials file.
                                         If None, uses default credentials.
    
    Returns:
        pd.DataFrame: DataFrame containing the query results
        
    Raises:
        Exception: If there's an error executing the query
        
    Example:
        >>> query = "SELECT * FROM `project.dataset.table` LIMIT 100"
        >>> df = get_dataframe_from_bigquery("my-project", query)
    """
    try:
        # Initialize BigQuery client
        if credentials_path:
            client = bigquery.Client(
                project=project_id,
                credentials=bigquery.Client.from_service_account_json(credentials_path)
            )
        else:
            client = bigquery.Client(project=project_id)
        
        # Execute query and convert to DataFrame
        query_job = client.query(query)
        df = query_job.to_dataframe()
        
        return df
        
    except Exception as e:
        raise Exception(f"Error fetching data from BigQuery: {str(e)}")


def get_student_data_from_bigquery(
    project_id: str,
    dataset_id: str,
    table_id: str,
    credentials_path: Optional[str] = None,
    limit: Optional[int] = None
) -> pd.DataFrame:
    """
    Fetches student data from a specific BigQuery table.
    
    Args:
        project_id (str): Google Cloud project ID
        dataset_id (str): BigQuery dataset ID
        table_id (str): BigQuery table ID
        credentials_path (Optional[str]): Path to service account JSON credentials file
        limit (Optional[int]): Maximum number of rows to fetch. If None, fetches all rows.
    
    Returns:
        pd.DataFrame: DataFrame containing student data
        
    Example:
        >>> df = get_student_data_from_bigquery(
        ...     "my-project",
        ...     "school_data",
        ...     "students",
        ...     limit=100
        ... )
    """
    # Build the query
    query = f"""
        SELECT 
            student_id,
            name,
            marks,
            average,
            class,
            section,
            roll_number
        FROM `{project_id}.{dataset_id}.{table_id}`
    """
    
    if limit:
        query += f" LIMIT {limit}"
    
    return get_dataframe_from_bigquery(project_id, query, credentials_path)


def get_filtered_student_data(
    project_id: str,
    dataset_id: str,
    table_id: str,
    min_average: Optional[float] = None,
    class_filter: Optional[str] = None,
    section_filter: Optional[str] = None,
    credentials_path: Optional[str] = None
) -> pd.DataFrame:
    """
    Fetches filtered student data from BigQuery based on criteria.
    
    Args:
        project_id (str): Google Cloud project ID
        dataset_id (str): BigQuery dataset ID
        table_id (str): BigQuery table ID
        min_average (Optional[float]): Minimum average score filter
        class_filter (Optional[str]): Filter by class (e.g., '10th')
        section_filter (Optional[str]): Filter by section (e.g., 'A')
        credentials_path (Optional[str]): Path to service account JSON credentials file
    
    Returns:
        pd.DataFrame: Filtered DataFrame containing student data
        
    Example:
        >>> df = get_filtered_student_data(
        ...     "my-project",
        ...     "school_data",
        ...     "students",
        ...     min_average=75.0,
        ...     class_filter="10th"
        ... )
    """
    # Build the base query
    query = f"""
        SELECT 
            student_id,
            name,
            marks,
            average,
            class,
            section,
            roll_number
        FROM `{project_id}.{dataset_id}.{table_id}`
        WHERE 1=1
    """
    
    # Add filters
    if min_average is not None:
        query += f" AND average >= {min_average}"
    
    if class_filter:
        query += f" AND class = '{class_filter}'"
    
    if section_filter:
        query += f" AND section = '{section_filter}'"
    
    query += " ORDER BY average DESC"
    
    return get_dataframe_from_bigquery(project_id, query, credentials_path)


# Example usage
if __name__ == "__main__":
    # Example 1: Basic query
    # df = get_dataframe_from_bigquery(
    #     project_id="your-project-id",
    #     query="SELECT * FROM `your-project.dataset.table` LIMIT 10"
    # )
    # print(df.head())
    
    # Example 2: Get student data
    # df = get_student_data_from_bigquery(
    #     project_id="your-project-id",
    #     dataset_id="school_data",
    #     table_id="students",
    #     limit=50
    # )
    # print(df.head())
    
    # Example 3: Get filtered student data
    # df = get_filtered_student_data(
    #     project_id="your-project-id",
    #     dataset_id="school_data",
    #     table_id="students",
    #     min_average=75.0,
    #     class_filter="10th"
    # )
    # print(f"High performers in 10th grade: {len(df)} students")
    # print(df.head())
    
    print("BigQuery DataFrame methods created successfully!")
    print("Uncomment the examples above and add your project details to test.")
