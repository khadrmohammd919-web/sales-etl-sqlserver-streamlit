# End-to-End Sales ETL Pipeline (Python, SQL Server & Streamlit)

An end-to-end data engineering pipeline built with **Python**, **Pandas**, **SQLAlchemy**, **PyODBC**, **Microsoft SQL Server**, and **Streamlit**.

## Pipeline Workflow
1. **Extract:** Reads raw sales records from `DATA PRO.csv`.
2. **Transform (Clean & Normalize):**
   - Drops duplicate rows.
   - Fills missing `Price` values with the mean and missing `City` values with `"Unknown"`.
   - Parses `OrderDate` into `datetime64` using mixed-format handling (`errors="coerce"`).
3. **Load:**
   - Saves the cleaned dataset to `Clean_data.csv`.
   - Loads the cleaned data into SQL Server (`DataEng_Project` -> `Clean_Sales`) using `if_exists="replace"`.
4. **Visualize & Run:** Interactive **Streamlit** dashboard (`app.py`) with quick execution via `run_app.bat`.

## Tech Stack
- **Language:** Python
- **Data Manipulation:** Pandas
- **Database Connectivity:** SQLAlchemy, PyODBC
- **Database:** Microsoft SQL Server (`.\SQLEXPRESS`)
- **UI & Automation:** Streamlit, Windows Batch (`run_app.bat`)
-