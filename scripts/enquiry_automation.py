import os
import pandas as pd
import matplotlib.pyplot as plt


# Create outputs folder if it does not exist
os.makedirs("outputs", exist_ok=True)


# Load customer enquiry data
data = pd.read_csv("data/customer_enquiries.csv")


# Clean column text
data["Message"] = data["Message"].str.lower()
data["Timeline"] = data["Timeline"].str.lower()


def classify_enquiry(message):
    """
    Classifies the enquiry based on keywords in the customer's message.
    """

    if "appointment" in message or "booking" in message or "reminder" in message:
        return "Appointment Automation"

    elif "website" in message:
        return "Website Development"

    elif "social media" in message or "instagram" in message or "content" in message:
        return "Social Media Automation"

    elif "sales data" in message or "dashboard" in message or "track" in message:
        return "Data Analysis / Dashboard"

    elif "chatbot" in message or "ai" in message:
        return "AI Chatbot Automation"

    elif "order" in message or "email updates" in message:
        return "Order Automation"

    elif "registration" in message or "student" in message:
        return "Registration Automation"

    else:
        return "General Enquiry"


def detect_urgency(timeline):
    """
    Detects how urgent the enquiry is.
    """

    if "asap" in timeline:
        return "High"

    elif "2 weeks" in timeline:
        return "Medium"

    elif "1 month" in timeline:
        return "Medium"

    else:
        return "Low"


def calculate_lead_score(budget, urgency):
    """
    Scores the lead based on budget and urgency.
    """

    score = 0

    if budget >= 1000:
        score += 50
    elif budget >= 700:
        score += 35
    elif budget >= 400:
        score += 20
    else:
        score += 10

    if urgency == "High":
        score += 40
    elif urgency == "Medium":
        score += 25
    else:
        score += 10

    return score


def suggest_action(lead_score, urgency):
    """
    Suggests the best next action for the business.
    """

    if lead_score >= 80:
        return "Book discovery call immediately"

    elif lead_score >= 55:
        return "Send proposal and follow up within 24 hours"

    elif lead_score >= 35:
        return "Send service information and follow up later"

    else:
        return "Add to nurture list"


# Apply automation logic
data["Enquiry_Category"] = data["Message"].apply(classify_enquiry)
data["Urgency_Level"] = data["Timeline"].apply(detect_urgency)
data["Lead_Score"] = data.apply(
    lambda row: calculate_lead_score(row["Budget"], row["Urgency_Level"]),
    axis=1
)
data["Suggested_Action"] = data.apply(
    lambda row: suggest_action(row["Lead_Score"], row["Urgency_Level"]),
    axis=1
)


# Save organised enquiry data
data.to_csv("outputs/organised_customer_enquiries.csv", index=False)


# Save high priority leads
high_priority_leads = data[data["Lead_Score"] >= 80]
high_priority_leads.to_csv("outputs/high_priority_leads.csv", index=False)


# Create summary report
total_enquiries = len(data)
high_priority_count = len(high_priority_leads)
average_budget = data["Budget"].mean()
top_category = data["Enquiry_Category"].value_counts().idxmax()


with open("outputs/enquiry_summary_report.txt", "w") as report:
    report.write("SMART BUSINESS ENQUIRY AUTOMATION REPORT\n")
    report.write("----------------------------------------\n")
    report.write(f"Total Enquiries: {total_enquiries}\n")
    report.write(f"High Priority Leads: {high_priority_count}\n")
    report.write(f"Average Budget: €{average_budget:.2f}\n")
    report.write(f"Most Common Enquiry Category: {top_category}\n\n")

    report.write("Enquiries by Category:\n")
    report.write(data["Enquiry_Category"].value_counts().to_string())
    report.write("\n\n")

    report.write("Recommended Business Actions:\n")
    report.write("- Contact high-priority leads first.\n")
    report.write("- Use enquiry categories to assign leads to the right service area.\n")
    report.write("- Follow up quickly with urgent and high-budget enquiries.\n")
    report.write("- Track repeated enquiry types to improve service offerings.\n")


# Create chart
category_counts = data["Enquiry_Category"].value_counts()

category_counts.plot(kind="bar")
plt.title("Customer Enquiries by Category")
plt.xlabel("Enquiry Category")
plt.ylabel("Number of Enquiries")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("outputs/enquiries_by_category.png")


print("Automation completed successfully.")
print("Organised enquiries saved in the outputs folder.")
print("High priority leads saved in the outputs folder.")
print("Summary report and chart created successfully.")