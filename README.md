# 2020 Market Volatility Tracker

The primary objective of this project is to quantify and compare the resilience of FAANG stocks against the broader market (S&P 500) during the onset of the 2020 global economic shift.  This was done using `Python` and `SQLite`, which allowed me to process the raw daily CSV data and create a strucutured relational format.

By building this tool, I aimed to:

* **Bridge the gap** between raw, unstructured CSV financial data and a queryable relational database.

* **Visualize Volatility**: Create a clear, weekly breakdown of percentage gains and losses to identify which tech giants outperformed the market index.

* **Practice Data Engineering**: Implement a robust ETL (Extract, Transform, Load) pipeline that handles date formatting, data filtering, and complex calculations automatically.

## Features
* **Selective Data Ingestion**: Specifically filters and processes records from the first six months of 2020.

* **Weekly Performance Normalization**: Aggregates daily "Adjusted Close" prices into weekly intervals using ISO week numbering.

* **Automated Schema Management**: Ensures a clean data state by automatically managing SQLite tables on every execution.

* **Relational Storage**: Migrates flat CSV data into a structured SQLite database (`2020_comparison.sqlite`) for long-term analysis.

* **Comparative Reporting**: Generates a CLI-based dashboard that joins multiple SQL tables to display side-by-side performance.

## Built With
* **Python 3.x**: Core logic and data processing.

* **SQLite3**: Relational engine for storing and joining weekly return data.

* **Standard Libraries**:

  * `csv`: For parsing historical market data.

  * `datetime`: For precise date-to-week conversion.

  * `collections (defaultdict)`: For efficient data grouping.

## Key Achievement in This Code

The primary technical challenge solved in this script was the **implementation of an iterative look-back logic** to calculate weekly percentage changes.

Unlike a simple row-by-row calculation, this script:

* **Handles Edge Cases**: It distinguishes between the "First Week" of the dataset (calculating change from Monday to Friday) and "Subsequent Weeks" (calculating change from the previous Friday's close).

* **Data Joinery**: It successfully performs a complex data pivot by extracting information from six disparate SQL tables and joining them into a single, unified terminal view using a dictionary-mapping technique.

* **Accuracy**: By using `Adj Close` values, the script accounts for corporate actions like stock splits and dividends, providing a more accurate representation of 2020's market behavior.
