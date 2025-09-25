# Flight Delay Analysis - Big Data Course Project

**Dataset Source**: [Kaggle Flight Delay Dataset 2018-2022](https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022)

## Project Overview

This project demonstrates Big Data processing and analysis capabilities using the US Flight Delay dataset (2019). The analysis processes **8+ million flight records**.


### Dataset Specifications
- **Full Dataset**: 25.78 GB (2018-2022)
- **Project Subset**: 2.82 GB (2019 data selected for analysis)
- **Scale**: 8,091,684 flight records (2019 subset)- **Features**: 62 detailed attributes per flight
- **Coverage**: 26 airlines, 373 airports, 6,679+ unique routes
- **Geographic Scope**: All 50+ US states and territories

---

## Project Architecture

### Data Pipeline
```mermaid
flowchart TD
    A[Kaggle Dataset<br/>25.78 GB] --> B[2019 Subset<br/>2.82 GB]
    B --> C[Data Cleaning<br/>Missing Values]
    C --> D[Business Insights<br/>Recommendations]
    
    A1[8M+ Records] --> B1[62 Features]
    B1 --> C1[Data Quality]
    C1 --> D1[Visualization]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0 
```

### Project Structure

```
bigdata/
├── data/
│   ├── Airlines.csv                           # Airlines reference data
│   ├── Combined_Flights_2018.csv              # 2018 flight data
│   ├── Combined_Flights_2018.parquet          # 2018
│   ├── Combined_Flights_2019.csv              # Original 2019 subset (2.82GB)
│   ├── Combined_Flights_2019.parquet          # 2019  
│   ├── Combined_Flights_2019_cleaned.parquet  # Cleaned dataset  
│   ├── Combined_Flights_2020.csv              # 2020 flight data
│   ├── Combined_Flights_2020.parquet          # 2020
│   ├── Combined_Flights_2021.csv              # 2021 flight data
│   ├── Combined_Flights_2021.parquet          # 2021
│   ├── Combined_Flights_2022.csv              # 2022 flight data
│   ├── Combined_Flights_2022.parquet          # 2022
│   ├── readme.html                            # Dataset documentation (HTML)
│   └── readme.md                              # Dataset documentation (Markdown)
├── detailed_data_analysis.ipynb               # Main notebook
├── data_cleaning.ipynb                        # Data preprocessing notebook
├── initial_data_analysis.ipynb                # Initial exploratory analysis
├── download_dataset.py                        # Kaggle dataset downloader
├── README.md                                  # Project documentation
├── requirements.txt                           # Python dependencies
```
 