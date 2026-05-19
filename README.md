# Smart Business Enquiry Automation

## Project Overview

Smart Business Enquiry Automation is a Python-based automation project designed to help small businesses organise, classify, and prioritise customer enquiries.

The project reads customer enquiry data from a CSV file, processes each enquiry, classifies the enquiry type, detects urgency, calculates a lead score, suggests the next business action, and generates organised output files for business decision-making.

This project demonstrates how automation can help a business respond faster, prioritise high-value leads, and improve customer follow-up.

## Problem Statement

Small businesses often receive customer enquiries through websites, emails, social media, WhatsApp, or online forms. Without a clear system, it can be difficult to identify which enquiries are urgent, which leads are high value, and which service area each enquiry belongs to.

This project solves that problem by using Python automation to organise customer enquiries and support faster decision-making.

## Features

- Reads customer enquiries from a CSV file
- Cleans enquiry message text
- Classifies enquiries into service categories
- Detects urgency level based on customer timeline
- Calculates lead score using budget and urgency
- Suggests the best next action for each enquiry
- Identifies high-priority leads
- Generates organised enquiry output files
- Creates a summary business report
- Creates a chart showing enquiries by category

## Tools Used

- Python
- pandas
- matplotlib
- CSV
- VS Code
- GitHub

## Project Structure

```text
smart-business-enquiry-automation/
│
├── data/
│   └── customer_enquiries.csv
│
├── scripts/
│   └── enquiry_automation.py
│
├── outputs/
│   ├── organised_customer_enquiries.csv
│   ├── high_priority_leads.csv
│   ├── enquiry_summary_report.txt
│   └── enquiries_by_category.png
│
├── README.md
└── requirements.txt
```

## How to Run This Project

1. Install the required libraries:

```bash
pip install -r requirements.txt
```

2. Run the automation script:

```bash
python scripts/enquiry_automation.py
```

3. After running the script, check the `outputs` folder for the generated files.

The script will create:

```text
organised_customer_enquiries.csv
high_priority_leads.csv
enquiry_summary_report.txt
enquiries_by_category.png
```

## Input Data

The project uses a fictional customer enquiry dataset stored in:

```text
data/customer_enquiries.csv
```

The dataset includes:

- Enquiry ID
- Customer name
- Email
- Business type
- Enquiry message
- Budget
- Timeline

All customer information and email addresses used in this project are fictional and created for portfolio purposes.

## Automation Logic

The project uses rule-based automation logic to classify and prioritise enquiries.

### 1. Enquiry Classification

The system checks keywords in the customer message and classifies each enquiry into a service category.

Example categories include:

- Appointment Automation
- Website Development
- Social Media Automation
- Data Analysis / Dashboard
- AI Chatbot Automation
- Order Automation
- Registration Automation
- General Enquiry

### 2. Urgency Detection

The system checks the customer timeline and assigns an urgency level:

- High
- Medium
- Low

For example, enquiries with `ASAP` are treated as high urgency.

### 3. Lead Scoring

The system calculates a lead score based on:

- Customer budget
- Urgency level

Higher-budget and urgent enquiries receive higher lead scores.

### 4. Suggested Business Action

Based on the lead score, the system recommends the next action, such as:

- Book discovery call immediately
- Send proposal and follow up within 24 hours
- Send service information and follow up later
- Add to nurture list

## Example Output Columns

After running the automation script, the organised output file includes the original customer enquiry data plus new columns created by the automation system.

Example added columns:

| Column Name | Description |
|---|---|
| `Enquiry_Category` | The service category assigned to the enquiry |
| `Urgency_Level` | The urgency level based on the customer timeline |
| `Lead_Score` | A score calculated from the budget and urgency |
| `Suggested_Action` | Recommended next step for the business |

These output columns help the business quickly understand which enquiries need immediate attention.

## Output Files

The script generates the following files inside the `outputs` folder:

### 1. Organised Customer Enquiries

```text
outputs/organised_customer_enquiries.csv
```

This file contains all customer enquiries with added automation results.

### 2. High Priority Leads

```text
outputs/high_priority_leads.csv
```

This file contains only the strongest leads that should be followed up quickly.

### 3. Summary Report

```text
outputs/enquiry_summary_report.txt
```

This file contains a simple business summary, including total enquiries, high-priority leads, average budget, and the most common enquiry category.

### 4. Enquiry Category Chart

```text
outputs/enquiries_by_category.png
```

This chart shows the number of enquiries in each category.

## Business Value

This project shows how automation can help a small business:

- Save time when reviewing enquiries
- Identify urgent customer requests quickly
- Prioritise high-value leads
- Improve customer follow-up
- Organise enquiries by service area
- Make better decisions from enquiry data

## What I Demonstrated

Through this project, I demonstrated my ability to:

- Use Python to automate a business workflow
- Work with CSV data
- Clean and process text data
- Apply rule-based classification logic
- Score and prioritise customer leads
- Generate structured output files
- Create a business summary report
- Build a simple data visualisation
- Organise a Python automation project professionally on GitHub
- Translate a real business problem into a technical solution

## Future Improvements

In the future, I would like to improve this project by:

- Connecting the automation system to a website contact form
- Sending email notifications for high-priority leads
- Storing enquiries in a database such as SQLite or PostgreSQL
- Building a dashboard with Streamlit, Power BI, or Tableau
- Adding search and filter options for enquiries
- Using an AI model or API to classify messages more intelligently
- Adding customer follow-up status tracking
- Creating an admin interface for managing leads
- Deploying the project online for real-time use
- Connecting it to CRM tools used by small businesses

## Project Status

I built this project as part of my portfolio to demonstrate how Python automation can solve a real business problem.

The project is complete in its current version and successfully organises, classifies, scores, and prioritises customer enquiries. It also generates useful output files, including organised enquiry data, high-priority leads, a summary report, and a visual chart.

This project can be expanded into a more advanced AI-powered enquiry management system for small businesses. Future versions could include a web form, database connection, email notifications, dashboard, CRM integration, and AI-based message classification.

I welcome feedback, suggestions, and opportunities to improve or expand this project further.