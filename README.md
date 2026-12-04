# large-scale-data-management-project-

## Prerequisites

- **Python** 3.10+
- **PostgreSQL** 16+ (running locally)
- Python packages:
  bash 
  ```pip install streamlit psycopg2-binary pandas```

## How to run

Create the postgresSQL database:

```psql -U postgres -c "CREATE DATABASE dnd;"```

Navigate into the code/ directory so the relative 'data/*.csv' paths in insertion.sql resolve properly:

```cd code```

Create the tables and indexes:

```psql -U postgres -d dnd -f schema.sql```

Load the CSV data:

```psql -U postgres -d dnd -f insertion.sql```

Start the Streamlit server from inside the code/ directory:

```streamlit run project.py```
or if above command does not work:
```python -m streamlit run project.py```