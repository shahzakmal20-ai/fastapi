from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class loanApplication(BaseModel):
#     applicant_name: str
#     applicant_age: int
#     loan_amount: float
#     loan_term: int  # in months
#     interest_rate: float  # annual interest rate in percentage

# @app.post("/predict")
# def predict_loan_approval(loan_application: loanApplication):
#     # Placeholder logic - replace with actual loan approval prediction logic
#     if loan_application.applicant_age < 18:
#         approval_status = "Rejected"
#     elif loan_application.loan_amount > 50000:
#         approval_status = "Pending Review"
#     else:
#         approval_status = "Approved"    

#     return {"approval_status": approval_status, "applicant_name": loan_application.applicant_name, "loan_amount": loan_application.loan_amount}


class student(BaseModel):
    name: str
    age: int
    marks: float



@app.post("/results")
def predict_student_results(student: student):
    # Placeholder logic - replace with actual student results prediction logic
    if student.marks >= 90:
        result_status = "Passed"
        grade_status = "Excellent"
    elif student.marks >= 75:
        result_status = "Passed"
        grade_status = "Good"
    elif student.marks >= 50:
        result_status = "Passed"
        grade_status = "Average"
    else:
        result_status = "Failed"
        grade_status = "Poor"

    return {"result_status": result_status, "grade_status": grade_status, "student_name": student.name, "marks": student.marks}














#