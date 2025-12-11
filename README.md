# QABrains Behave Playwright Demo

## 📌 Overview
This repository showcases a **QA automation demo project** using **Behave (BDD framework)** and **Playwright (browser automation)**.  
It is part of my **automation portfolio** under the `jenolva-automation` organization, designed to highlight practical test automation skills for recruiters, collaborators, and mentees.

---

## 🎯 Purpose
- Demonstrate **behavior-driven development (BDD)** with clear, human-readable test scenarios.
- Showcase **Playwright’s modern browser automation capabilities** for end-to-end testing.
- Provide a **recruiter-friendly portfolio project** that reflects technical depth and clean documentation.
- Serve as a **mentoring resource** for students and junior testers learning automation workflows.

---

## 🛠 Tech Stack
- **Language:** Python  
- **Frameworks:** Behave (BDD), Playwright  
- **Version Control:** Git + GitHub  
- **CI/CD Ready:** Easily integratable with GitHub Actions or other pipelines

---

## 🚀 Features
- ✅ BDD scenarios written in **Gherkin syntax** (`Given`, `When`, `Then`)  
- ✅ Automated browser tests with **Playwright**  
- ✅ Modular test structure for scalability  
- ✅ Clear commit history to demonstrate professional Git practices  

---

## 📂 Project Structure
qabrains-behave-playwright-demo/
│── features/
    ├── pages/              # Page classes  
    ├── steps/              # Step definitions
    ├── testdata/           # Contains datasets for parameterizing Behave step definitions
    ├── environment.py      # Test setup/teardown
    ├── requirements.txt    # Dependency file for installing necessary libraries
    ├── *.feature           # BDD scenarios
├── .gitignore
---

## 🧑‍💻 How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/jenolva-automation/qabrains-behave-playwright-demo.git
2. Install dependencies:
    pip install -r requirements.txt
3. Install Chromium    
4. Set-up virtual enviroment:
    python -m venv venv1
    venv/Scripts/activate
5. Run tests with Allure reporting:
    *Install command line tool:
    npm install -g allure-commandline
    *Execute Behave tests with Allure formatter:
    behave features\login.feature -f allure_behave.formatter:AllureFormatter -o allure-results --no-capture
6. Generate HTML report:
   allure generate allure-results --clean -o allure-report
7. Open the report the report:
    allure serve allure-results